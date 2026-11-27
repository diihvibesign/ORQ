#!/usr/bin/env python3
"""Verifica testes, documentação e compilação sem serviços externos."""
import compileall
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env['PYTHONPATH'] = str(root / 'src')
    result = subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-v'], cwd=root, env=env)
    if result.returncode:
        return result.returncode
    errors = []
    markdown = [root / name for name in ('README.md', 'ROADMAP.md', 'CHANGELOG.md', 'CONTRIBUTING.md', 'SECURITY.md')]
    markdown += sorted((root / 'docs').rglob('*.md')) + sorted((root / 'examples').rglob('*.md'))
    for path in markdown:
        if not path.exists():
            errors.append(f'Arquivo obrigatório ausente: {path.relative_to(root)}')
            continue
        for target in re.findall(r'\]\(([^\s)]+)\)', path.read_text(encoding='utf-8')):
            if target.startswith(('#', 'http://', 'https://', 'mailto:')):
                continue
            destination = unquote(target.split('#', 1)[0])
            if not (path.parent / destination).exists():
                errors.append(f'{path.relative_to(root)}: link inexistente {target}')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    if not compileall.compile_dir(root / 'src', quiet=1):
        return 1
    print('OK: testes, links Markdown locais e compilação Python.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
