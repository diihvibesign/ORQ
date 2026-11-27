# ORQ — Universal Multi-Agent Orchestrator

**Organize o contexto de um projeto e prepare trabalho para agentes de IA pelo terminal.**

O ORQ é uma ferramenta local em Python, reutilizável em diferentes repositórios. Reúne
inventário do código, documentação Markdown e seu pedido em um pacote de planejamento.
As notas podem ser editadas no Obsidian, sem depender dele para executar o ORQ.

**Versão 0.2.0 · Alpha local · Python 3.11+ · suporte inicial a Debian 12+.**
Esta versão prepara o trabalho; ainda não chama Claude, Codex ou Antigravity nem executa tarefas.
A especificação descreve o produto futuro. O [mapa de atendimento](docs/specifications/IMPLEMENTATION-STATUS.md)
mostra o que existe, o que é parcial e o que falta para a versão 1.0.

## Comece aqui

1. [Instale o ORQ uma vez](docs/guides/INSTALLATION.md).
2. [Use em um projeto em poucos passos](docs/guides/QUICKSTART.md).
3. [Siga o fluxo diário e retome trabalhos](docs/guides/WORKFLOW.md).

## Instalação rápida a partir deste repositório

Após clonar ou extrair o repositório, entre na pasta do ORQ:

```bash
python3 --version                      # 3.11 ou superior
python3 -m venv .venv
.venv/bin/python -m pip install -e .
.venv/bin/orq --version
.venv/bin/orq doctor
```

Para chamá-lo de qualquer diretório, crie um comando pessoal. O script abaixo não sobrescreve
um arquivo ou link existente; se o comando já foi instalado, veja o [guia de instalação](docs/guides/INSTALLATION.md):

```bash
python3 scripts/install_command.py
```

Coloque `~/.local/bin` no `PATH`, se necessário. Não é preciso ativar o ambiente virtual do ORQ
nem instalar o ORQ dentro do ambiente de cada projeto. Consulte o guia para instalação sem rede.

## Use em qualquer projeto

Troque o caminho pelo projeto que deseja organizar. O código do ORQ fica separado dele:

```bash
orq init /caminho/do/meu-projeto
orq audit /caminho/do/meu-projeto
orq context --path /caminho/do/meu-projeto --query "autenticação e testes"
orq plan --path /caminho/do/meu-projeto "Planejar autenticação com testes e critérios de aceitação"
orq status /caminho/do/meu-projeto
```

`init` cria arquivos ausentes e preserva configurações e notas existentes. Ele pode criar uma
pasta nova para o projeto. Abra `knowledge/` como Vault no Obsidian e preencha as notas antes
de preparar o primeiro pacote. Os comandos atuais não instalam dependências do projeto,
não executam scripts dele e não fazem commits, merges ou pushes nele.

```text
meu-projeto/
├── knowledge/                     # Conhecimento duradouro: editável no Obsidian
│   ├── 00-Home/ORQ-Home.md         # Índice
│   ├── 01-Project/                # Objetivo, convenções e segurança
│   ├── 02-Requirements/           # Requisitos e critérios de aceitação
│   ├── 03-Architecture/           # Componentes e fluxos
│   ├── 04-Decisions/              # Decisões e justificativas
│   ├── 05-Research/               # Referências
│   ├── 06-Operations/             # Executar, testar e diagnosticar
│   └── 07-Logs/                   # Histórico relevante
├── .orq/                          # Dados locais do ORQ
│   ├── config.toml
│   ├── audits/                    # Relatórios estruturais
│   ├── context/                   # Seleções de notas e manifesto
│   ├── plans/PLAN-.../            # REQUEST.md, CONTEXT.md, PLAN.md e TASKS/
│   ├── tasks/                     # Reservado; sem execução nesta versão
│   ├── reports/                   # Reservado para resultados
│   └── history/                   # Reservado; sem eventos persistentes ainda
└── ...                            # Seu código
```

O ORQ não modifica automaticamente o `.gitignore` do projeto administrado.
[Escolha o que versionar](docs/guides/CONFIGURATION.md#git-e-notas-privadas) antes de publicar.

## Comandos disponíveis

| Comando | Resultado |
|---|---|
| `orq doctor` | Localiza ferramentas; não verifica login dos provedores |
| `orq init [path]` | Inicializa configuração e Vault, preservando arquivos existentes |
| `orq audit [path]` | Relatório estrutural local, sem executar testes |
| `orq context --path PATH --query "assunto"` | Contexto priorizado lexicalmente, com manifesto |
| `orq plan --path PATH "pedido"` | Pacote em rascunho para planejamento manual ou assistido por IA |
| `orq plan --path PATH --request-file pedido.txt` | Mesmo fluxo, com pedido UTF-8 em arquivo |
| `orq status [path]` | Contagens e caminho do último pacote |

Sem `path`, o projeto é o diretório atual. Use `--help` em qualquer comando.
`init`, `audit`, `context`, `plan` e `status` aceitam `--json` para uso por scripts.
O arquivo do pedido é relativo ao diretório atual, não ao `--path`.
Detalhes e códigos de saída: [referência da CLI](docs/guides/CLI.md).

## Um pacote não é uma tarefa aprovada

O próximo passo é revisar `REQUEST.md` e `CONTEXT.md`, e usar `PLAN.md` para elaborar o plano.
Você pode usar sua ferramenta de IA preferida manualmente. O ORQ não transmite esses arquivos.
[Veja como pedir o plano e registrar tarefas](docs/guides/WORKFLOW.md).

Ainda não existem os comandos `validate`, `approve`, `run`, `review`, `integrate` ou `report`.
Aprovação, revisão e execução são manuais. As opções de autonomia no TOML registram a política
pretendida; não são um mecanismo de autorização ou sandbox já implementado.

## Exemplo reproduzível

```bash
python3 scripts/demo.py
```

O exemplo usa uma pasta temporária, um pequeno projeto Python e notas fictícias. Executa
`init → audit → context → plan → status` e testa o projeto de exemplo sem acionar provedores.
Mostra onde o pacote foi criado para que você possa abri-lo e conferir.

## Documentação

- [Instalação, atualização e remoção](docs/guides/INSTALLATION.md)
- [Primeiro projeto](docs/guides/QUICKSTART.md)
- [Uso diário, IA e Obsidian](docs/guides/WORKFLOW.md)
- [Configuração, limites e Git](docs/guides/CONFIGURATION.md)
- [Todos os comandos](docs/guides/CLI.md)
- [Solução de problemas](docs/guides/TROUBLESHOOTING.md)
- [Preparação para o repositório remoto](docs/guides/PUBLISHING.md)
- [Segurança e privacidade](SECURITY.md)
- [Arquitetura implementada](docs/architecture/FOUNDATION.md)
- [Especificação original](docs/specifications/ORQ-TECHNICAL-SPEC.md)
- [Atendimento à especificação](docs/specifications/IMPLEMENTATION-STATUS.md)
- [Roadmap](ROADMAP.md) · [Histórico](CHANGELOG.md) · [Contribuição](CONTRIBUTING.md)

## Verificação para desenvolvimento

```bash
python3 scripts/check.py
```

Executa testes locais, valida links internos da documentação e compila o pacote.
A CI também verifica instalação e empacotamento; o status remoto só existirá após subir o repositório.
Não há dependências externas de runtime, login de IA ou conta Obsidian necessários para esses testes.

## Licença e publicação

**Direitos reservados**, conforme [LICENSE](LICENSE). Este projeto não é distribuído sob uma
licença de código aberto. O repositório remoto, sua visibilidade e eventual mudança de licença
serão definidos pelo titular. Esta preparação não publica arquivos nem cria tag `v1.0.0`.
