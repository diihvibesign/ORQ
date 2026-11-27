#!/usr/bin/env python3
"""Cria um link pessoal sem sobrescrever arquivos ou links existentes."""
import argparse
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bin-dir', type=Path, default=Path.home() / '.local/bin')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    executable = root / '.venv/bin/orq'
    if not executable.is_file():
        print('Instale primeiro: .venv/bin/python -m pip install -e .', file=sys.stderr)
        return 1
    target = args.bin_dir.expanduser() / 'orq'
    if target.is_symlink() and target.resolve() == executable.resolve():
        print(f'Comando já instalado: {target}')
        return 0
    if target.exists() or target.is_symlink():
        print(f'Destino já existe; confira antes de alterar: {target}', file=sys.stderr)
        return 1
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(executable)
    except OSError as error:
        print(f'Não foi possível criar o comando: {error}', file=sys.stderr)
        return 1
    print(f'Comando criado: {target} -> {executable}')
    print(f'Inclua no PATH, se necessário: {target.parent}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
