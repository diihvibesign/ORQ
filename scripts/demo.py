#!/usr/bin/env python3
"""Demonstra o fluxo em um projeto fictício temporário, sem serviços externos."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--installed', action='store_true', help='Usar pacote instalado em vez de src/')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    folder = Path(tempfile.mkdtemp(prefix='orq-demo-'))
    project = folder / 'project'
    shutil.copytree(root / 'examples/python-project', project, ignore=shutil.ignore_patterns('__pycache__'))
    env = os.environ.copy()
    if not args.installed:
        env['PYTHONPATH'] = str(root / 'src')
    else:
        env.pop('PYTHONPATH', None)
    def run(*arguments: str) -> dict:
        result = subprocess.run([sys.executable, '-m', 'orq', *arguments, '--json'],
                                env=env, cwd=folder, text=True, capture_output=True, check=True)
        return json.loads(result.stdout)
    try:
        run('init', str(project))
        (project / 'knowledge/01-Project/PROJECT.md').write_text(
            '# Calculadora de orçamento\n\nSomar itens inteiros para um orçamento local.\n'
            'Escopo: CLI simples, sem rede ou autenticação.\n', encoding='utf-8')
        (project / 'knowledge/02-Requirements/REQUIREMENTS.md').write_text(
            '# Requisitos\n\nSomar itens positivos e negativos. Cobrir lista vazia e múltiplos itens em testes.\n', encoding='utf-8')
        audit = run('audit', str(project))
        context = run('context', '--path', str(project), '--query', 'orçamento testes')
        plan = run('plan', '--path', str(project), 'Planejar testes adicionais para o orçamento sem mudar a API pública.')
        status = run('status', str(project))
        subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-v'], cwd=project, check=True)
    except (subprocess.CalledProcessError, OSError, json.JSONDecodeError) as error:
        print(f'Demo falhou: {error}', file=sys.stderr)
        if isinstance(error, subprocess.CalledProcessError) and error.stderr:
            print(error.stderr, file=sys.stderr)
        return 1
    print(json.dumps({'project': str(project), 'audit': audit['report'], 'context': context['report'],
                      'plan_dir': plan['plan_dir'], 'counts': status['counts']}, ensure_ascii=False, indent=2))
    print('Demonstração concluída. Arquivos preservados na pasta temporária para inspeção.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
