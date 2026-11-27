import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest

from orq.audit import inspect_project, run_audit
from orq.cli import main
from orq.context import collect_context
from orq.core import Project, ProjectError
from orq.planner import create_plan


class ContextAndCLITests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'project with spaces'
        self.project = Project.initialize(self.root)
        self.vault = self.project.vault

    def config(self, **values):
        # Fresh validated instance, without mutating the on-disk project configuration.
        config = Project.load(self.root).config
        config['context'].update(values)
        return Project(self.root, config)

    def cli(self, *args):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main(list(args))
        return code, stdout.getvalue(), stderr.getvalue()

    def test_query_prioritizes_relevant_note_after_index(self):
        (self.vault / 'aaa.md').write_text('# Cores\nTema de interface')
        (self.vault / 'zzz.md').write_text('# Autenticação\nAutenticação de usuários e login')
        result = collect_context(self.config(max_notes=2), 'autenticacao login')
        self.assertEqual([name for name, _ in result.documents], ['00-Home/ORQ-Home.md', 'zzz.md'])
        self.assertTrue(any(reason == 'limite de notas' for _, reason in result.excluded))

    def test_character_and_note_budgets_with_manifest(self):
        (self.vault / 'long.md').write_text('orçamento ' * 200)
        result = collect_context(self.config(max_notes=2, max_chars=180, max_file_chars=80), 'orçamento')
        self.assertLessEqual(len(result.text), 180)
        self.assertLessEqual(len(result.documents), 2)
        self.assertIn('truncado', result.manifest)
        self.assertIn('Notas omitidas', result.markdown())

    def test_secret_in_end_of_note_is_not_exposed(self):
        secret = 'sk-' + 'A' * 35
        (self.vault / 'note.md').write_text('a' * 15000 + '\n' + secret)
        result = collect_context(self.project)
        self.assertNotIn(secret, result.markdown())
        self.assertTrue(any(name == 'note.md' and 'possível segredo' in reason for name, reason in result.excluded))

    def test_private_globs_and_symlinks_are_omitted(self):
        (self.vault / 'private').mkdir()
        (self.vault / 'private/note.md').write_text('PRIVATE_MARKER')
        (self.vault / 'customer.md').write_text('CUSTOMER_MARKER')
        (self.vault / 'note.secret.md').write_text('SECRET_MARKER')
        outside = Path(self.temp.name) / 'outside'
        outside.mkdir()
        (outside / 'note.md').write_text('OUTSIDE_MARKER')
        (self.vault / 'linked').symlink_to(outside, target_is_directory=True)
        result = collect_context(self.config(exclude=['customer.md']))
        for marker in ['PRIVATE_MARKER', 'CUSTOMER_MARKER', 'SECRET_MARKER', 'OUTSIDE_MARKER']:
            self.assertNotIn(marker, result.markdown())

    def test_large_and_invalid_utf8_notes_are_omitted(self):
        (self.vault / 'large.md').write_bytes(b'a' * (1024 * 1024 + 1))
        (self.vault / 'binary.md').write_bytes(b'\xff')
        result = collect_context(self.project)
        self.assertTrue(any(name == 'large.md' for name, _ in result.excluded))
        self.assertTrue(any(name == 'binary.md' for name, _ in result.excluded))

    def test_special_files_are_not_read(self):
        pipe = self.vault / 'pipe.md'
        os.mkfifo(pipe)
        result = collect_context(self.project)
        self.assertTrue(any(name == 'pipe.md' for name, _ in result.excluded))
        code, _, error = self.cli('plan', '--path', str(self.root), '--request-file', str(pipe))
        self.assertEqual(code, 1)
        self.assertIn('arquivo regular', error)

    def test_invalid_context_limits_and_reserved_vault(self):
        path = self.root / '.orq/config.toml'
        original = path.read_text()
        for setting in ['max_notes = true', 'max_chars = 0', 'max_file_chars = 50001', 'exclude = "private"']:
            path.write_text(original + '\n' + setting + '\n')
            with self.subTest(setting=setting), self.assertRaises(ProjectError):
                Project.load(self.root)
        path.write_text(original.replace('vault_path = "knowledge"', 'vault_path = ".orq"'))
        with self.assertRaises(ProjectError):
            Project.load(self.root)

    def test_json_cli_and_request_file_with_spaces(self):
        request = Path(self.temp.name) / 'pedido com espaços.txt'
        request.write_text('Melhorar orçamento com testes', encoding='utf-8')
        code, output, error = self.cli('audit', str(self.root), '--json')
        self.assertEqual(code, 0, error)
        self.assertTrue(Path(json.loads(output)['report']).is_file())
        code, output, error = self.cli('plan', '--path', str(self.root), '--request-file', str(request), '--json')
        self.assertEqual(code, 0, error)
        plan = Path(json.loads(output)['plan_dir'])
        self.assertIn(request.read_text(), (plan / 'REQUEST.md').read_text())
        code, output, error = self.cli('status', str(self.root), '--json')
        self.assertEqual(code, 0, error)
        self.assertEqual(json.loads(output)['latest']['plans'], str(plan))
        code, output, error = self.cli('context', '--path', str(self.root), '--query', 'testes', '--json')
        self.assertEqual(code, 0, error)
        self.assertTrue(Path(json.loads(output)['report']).is_file())

    def test_conflicting_or_invalid_request_does_not_create_plan(self):
        run_audit(self.root)
        request = Path(self.temp.name) / 'request.txt'
        request.write_text('pedido')
        code, _, error = self.cli('plan', '--path', str(self.root), '--request-file', str(request), 'outro')
        self.assertEqual(code, 1)
        self.assertIn('não ambos', error)
        request.write_bytes(b'\xff')
        code, _, error = self.cli('plan', '--path', str(self.root), '--request-file', str(request))
        self.assertEqual(code, 1)
        self.assertIn('UTF-8', error)
        request.write_bytes(b'a' * 100001)
        self.assertEqual(self.cli('plan', '--path', str(self.root), '--request-file', str(request))[0], 1)
        self.assertEqual(list((self.root / '.orq/plans').iterdir()), [])

    def test_plan_uses_query_and_manifest(self):
        (self.vault / 'login.md').write_text('# Login\nDefinir recuperação de senha')
        run_audit(self.root)
        folder = create_plan(self.root, 'login')
        context = (folder / 'CONTEXT.md').read_text()
        self.assertIn('Notas incluídas', context)
        self.assertIn('login.md', context)

    def test_js_indicators_do_not_execute_project_commands(self):
        (self.root / 'package.json').write_text('{"scripts":{"test":"touch SHOULD_NOT_EXIST"}}')
        (self.root / 'tests').mkdir()
        (self.root / 'tests/app.test.ts').write_text('// fictício')
        report = run_audit(self.root).read_text()
        self.assertIn('JavaScript/TypeScript', report)
        self.assertIn('tests/app.test.ts', report)
        self.assertFalse((self.root / 'SHOULD_NOT_EXIST').exists())

    def test_inventory_limit_and_exclusions(self):
        (self.root / 'node_modules').mkdir()
        (self.root / 'node_modules/ignored.js').write_text('ignored')
        for index in range(5001):
            (self.root / f'file-{index:04d}.txt').touch()
        files, _, truncated = inspect_project(self.root)
        self.assertTrue(truncated)
        self.assertEqual(len(files), 5000)
        self.assertNotIn('node_modules/ignored.js', files)

    def test_missing_note_parent_fails_before_creating_config(self):
        fresh = Path(self.temp.name) / 'fresh'
        (fresh / 'knowledge').mkdir(parents=True)
        (fresh / 'knowledge/01-Project').write_text('not a directory')
        with self.assertRaises(ProjectError):
            Project.initialize(fresh)
        self.assertFalse((fresh / '.orq/config.toml').exists())


if __name__ == '__main__':
    unittest.main()
