# Instalação

[Voltar ao README](../../README.md)

## Requisitos

- Debian 12+ como ambiente inicial suportado.
- Python 3.11 ou superior, módulo `venv` e Git.
- Sem obrigação de instalar ferramentas de IA ou Obsidian nesta versão.

Se faltarem os componentes no Debian:

```bash
sudo apt update
sudo apt install git python3 python3-venv python3-pip
```

O ORQ não executa esses comandos por você. Não use `sudo pip` nem altere o Python do sistema.

## Instalar uma vez

Clone a URL real do seu repositório quando ela existir, ou extraia o pacote recebido.
Não há URL remota predefinida no projeto. Entre na pasta do ORQ e execute:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/orq --version
.venv/bin/orq doctor
python3 scripts/install_command.py
```

O instalador de comando cria apenas `~/.local/bin/orq`, apontando para o executável do ambiente
virtual existente. Recusa sobrescrever destinos. Reexecutá-lo com o mesmo link é seguro.
Se um link antigo já aponta para este ambiente, ele continua válido depois da atualização.

Para o terminal atual, se `orq` não for encontrado:

```bash
export PATH="$HOME/.local/bin:$PATH"
orq --help
```

Para novas sessões, coloque a mesma linha no arquivo de inicialização do seu shell, se ela ainda
não existir. No Bash de login, normalmente é `~/.profile`. Veja também [diagnóstico](TROUBLESHOOTING.md).

O ambiente do ORQ é independente dos ambientes dos projetos administrados. Não copie seu `.venv`
para outros computadores. Recrie-o com os comandos acima.

## Sem rede

O runtime usa somente a biblioteca padrão. Para trabalhar diretamente com o código:

```bash
PYTHONPATH=/caminho/do/orq/src python3 -m orq --help
```

Para instalar sem rede, você precisa ter `setuptools>=61` e `wheel` disponíveis no ambiente:

```bash
.venv/bin/python -m pip install --no-build-isolation --no-deps -e .
```

Se o backend não estiver disponível, prepare previamente um wheel em outro ambiente compatível.
A instalação normal pode baixar o backend do índice de pacotes; os comandos de uso do ORQ não fazem chamadas de rede.

## Instalar um wheel já preparado

Se recebeu `orq_orchestrator-0.2.0-py3-none-any.whl`, pode instalá-lo em um ambiente virtual:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --no-index --no-deps /caminho/do/orq_orchestrator-0.2.0-py3-none-any.whl
.venv/bin/orq --help
```

Isso instala uma cópia da versão, sem vínculo editável com o código-fonte. Documentação, scripts
e exemplos acompanham o ZIP ou sdist; o wheel contém o pacote executável. Para desenvolver,
prefira a instalação editável do repositório descrita acima.

## Atualizar

No repositório do ORQ, revise alterações locais antes de trazer uma versão nova:

```bash
git status
# Se o remoto estiver configurado e o diretório estiver pronto para atualizar:
git pull --ff-only
.venv/bin/python -m pip install -e .
.venv/bin/orq --version
python3 scripts/check.py
```

Não execute `git pull` dentro do projeto administrado para atualizar o ORQ.
Não existe migração automática de versões futuras de configuração. Esta versão lê `context_version = 1`.

## Remover

Remova o link `~/.local/bin/orq` somente se ele tiver sido criado para esta instalação.
Você pode desinstalar o pacote com `.venv/bin/python -m pip uninstall orq-orchestrator`.
As pastas `.orq/` e `knowledge/` dos projetos permanecem no lugar; faça backup antes de decidir removê-las.
