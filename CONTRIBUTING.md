# Desenvolvimento e alterações

O projeto está com direitos reservados. Este guia descreve o trabalho técnico; não concede
permissões adicionais de uso ou distribuição. Contribuições externas dependem de combinação
prévia com o titular e da definição das condições aplicáveis.

## Ambiente

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e .
python3 scripts/check.py
```

Use Python 3.11+ e preserve o funcionamento sem login de IA. O runtime usa biblioteca padrão.

## Responsabilidades

- `core/`: projetos, configuração, caminhos, IDs e transições.
- `audit.py`: inventário determinístico; não executar código do projeto inspecionado.
- `context.py`: seleção lexical, exclusões e manifesto.
- `planner.py`: pacote de rascunho; nenhuma execução ou aprovação implícita.
- `cli.py`: argumentos e apresentação; regras de domínio ficam fora da CLI.

Não crie módulos vazios para aparentar atendimento à especificação. Ao implementar uma
responsabilidade nova, defina contrato, erro esperado e critério verificável de conclusão.

## Validação

```bash
python3 scripts/check.py
python3 scripts/demo.py
.venv/bin/python -m pip wheel --no-deps --wheel-dir dist .
```

`check.py` usa unittest, verifica links Markdown locais e compila o código. A CI verifica
instalação de wheel e sdist. O demo usa arquivos fictícios e não precisa de contas externas.
Não rode testes sobre um projeto privado real quando uma fixture temporária for suficiente.

Antes de registrar alterações, revise `git diff` e `git status`. Atualize documentação e
CHANGELOG se o comportamento mudou. Registre alterações arquiteturais em `docs/decisions/`.
O [mapa da especificação](docs/specifications/IMPLEMENTATION-STATUS.md) deve refletir evidências reais.
