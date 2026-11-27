import contextlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from orq.core import Project, ProjectError, new_id
from orq.core.states import transition
from orq.audit import run_audit
from orq.planner import create_plan, collect_vault_context
from orq.cli import main


class FoundationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'project'
        self.project = Project.initialize(self.root)

    def change_config(self, old, new):
        path = self.root / '.orq/config.toml'
        path.write_text(path.read_text().replace(old, new))

    def test_full_local_flow_and_unique_packages(self):
        (self.root / 'pyproject.toml').write_text('[project]\nname="lab"\n')
        audit = run_audit(self.root)
        self.assertIn('Python', audit.read_text())
        self.assertNotIn('Documentos ausentes: 01-', audit.read_text())
        self.assertIn('(sem repositório Git)', audit.read_text())
        plan = create_plan(self.root, 'Organizar o projeto')
        self.assertIn('status: draft', (plan / 'PLAN.md').read_text())
        self.assertIn('PROJECT.md', (plan / 'CONTEXT.md').read_text())
        self.assertNotEqual(plan, create_plan(self.root, 'Outra tarefa'))
        self.assertNotEqual(audit, run_audit(self.root))

    def test_init_preserves_config_and_notes(self):
        note = self.project.vault / '01-Project/PROJECT.md'
        note.write_text('# Minha documentação\n')
        config = (self.root / '.orq/config.toml').read_bytes()
        Project.initialize(self.root)
        self.assertEqual(note.read_text(), '# Minha documentação\n')
        self.assertEqual((self.root / '.orq/config.toml').read_bytes(), config)

    def test_config_type_and_schema_errors_are_actionable(self):
        for old, new in [('context_version = 1', 'context_version = true'),
                         ('profile = "consumer"', 'profile = "unknown"'),
                         ('[privacy]', '[other]'),
                         ('exclude_secrets = true', 'exclude_secrets = "true"')]:
            with self.subTest(new=new):
                self.change_config(old, new)
                with self.assertRaises(ProjectError):
                    Project.load(self.root)
                self.change_config(new, old)

    def test_toml_error_does_not_echo_content(self):
        (self.root / '.orq/config.toml').write_text('private = "SENSITIVE')
        output = io.StringIO()
        with contextlib.redirect_stderr(output):
            result = main(['status', str(self.root)])
        self.assertEqual(result, 1)
        self.assertNotIn('SENSITIVE', output.getvalue())
        self.assertNotIn('Traceback', output.getvalue())

    def test_external_paths_rejected_without_partial_plan(self):
        run_audit(self.root)
        for key, value in [('vault_path', '../outside'), ('index_file', '../../outside.md'),
                           ('vault_path', '/tmp/outside')]:
            default = 'knowledge' if key == 'vault_path' else '00-Home/ORQ-Home.md'
            self.change_config(f'{key} = "{default}"', f'{key} = "{value}"')
            with self.assertRaises(ProjectError):
                create_plan(self.root, 'Task')
            self.assertEqual(list((self.root / '.orq/plans').iterdir()), [])
            self.change_config(f'{key} = "{value}"', f'{key} = "{default}"')

    def test_custom_vault_used_by_every_module(self):
        self.change_config('vault_path = "knowledge"', 'vault_path = "notes"')
        project = Project.initialize(self.root)
        self.assertTrue((project.vault / '03-Architecture/ARCHITECTURE.md').is_file())
        self.assertIn('/notes', run_audit(self.root).read_text())
        self.assertEqual(collect_vault_context(self.root, project.config)[0], project.vault)

    def test_legacy_context_defaults(self):
        path = self.root / '.orq/config.toml'
        path.write_text(path.read_text().split('[context]')[0])
        self.assertEqual(Project.load(self.root).vault, self.root / 'knowledge')

    def test_symlink_state_directory_rejected(self):
        external = Path(self.temp.name) / 'outside'
        external.mkdir()
        (self.root / '.orq/plans').rmdir()
        (self.root / '.orq/plans').symlink_to(external, target_is_directory=True)
        run_audit(self.root)
        with self.assertRaises(ProjectError):
            create_plan(self.root, 'Task')
        self.assertEqual(list(external.iterdir()), [])

    def test_symlink_vault_and_index_rejected(self):
        external = Path(self.temp.name) / 'outside.md'
        external.write_text('PRIVATE')
        index = self.project.vault / '00-Home/ORQ-Home.md'
        index.unlink()
        index.symlink_to(external)
        with self.assertRaises(ProjectError):
            Project.load(self.root)

    def test_symlink_notes_not_in_context(self):
        external = Path(self.temp.name) / 'outside.md'
        external.write_text('PRIVATE_MARKER')
        (self.project.vault / 'extra.md').symlink_to(external)
        run_audit(self.root)
        context = (create_plan(self.root, 'Task') / 'CONTEXT.md').read_text()
        self.assertNotIn('PRIVATE_MARKER', context)

    def test_secrets_names_excluded_from_inventory(self):
        for name in ['.env.production', 'private.pem', 'credentials.json']:
            (self.root / name).write_text('SECRET_MARKER')
        report = run_audit(self.root).read_text()
        self.assertIn('sensíveis excluídos: 3', report)
        self.assertNotIn('SECRET_MARKER', report)
        self.assertNotIn('.env.production', report)

    def test_empty_request_and_missing_audit(self):
        for request in [' ', 'Task']:
            with self.assertRaises(ProjectError if not request.strip() else ValueError):
                create_plan(self.root, request)
        self.assertEqual(list((self.root / '.orq/plans').iterdir()), [])

    def test_state_transitions(self):
        self.assertEqual(transition('plan', 'draft', 'awaiting_validation'), 'awaiting_validation')
        self.assertEqual(transition('task', 'review_pending', 'passed'), 'passed')
        for args in [('plan', 'draft', 'approved'), ('task', 'running', 'passed'),
                     ('plan', 'completed', 'in_progress'), ('unknown', 'a', 'b')]:
            with self.assertRaises(ProjectError):
                transition(*args)

    def test_cli_subprocess_flow(self):
        for args in [['status', str(self.root)], ['audit', str(self.root)],
                     ['plan', '--path', str(self.root), 'Organizar documentação']]:
            result = subprocess.run([sys.executable, '-m', 'orq', *args], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
        result = subprocess.run([sys.executable, '-m', 'orq', 'status', str(self.root / 'missing')], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertNotIn('Traceback', result.stderr)

    def test_ids_do_not_collide(self):
        self.assertEqual(len({new_id('RUN') for _ in range(1000)}), 1000)


if __name__ == '__main__':
    unittest.main()
