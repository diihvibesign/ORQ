# Referência da CLI 0.2

[Voltar ao README](../../README.md)

## Sintaxe

```text
orq --version
orq doctor
orq init [path] [--json]
orq audit [path] [--json]
orq context [--path PATH] [--query TEXTO] [--json]
orq plan [--path PATH] [--request-file ARQUIVO] [--json] [pedido ...]
orq status [path] [--json]
```

`path` assume o diretório atual. Cada comando tem `--help`.
Use aspas em caminhos com espaços e no texto do pedido.

## Arquivos gerados

| Comando | Destino | Condição |
|---|---|---|
| `init` | `.orq/config.toml`, diretórios locais e notas do Vault | Preserva o que já existe |
| `audit` | `.orq/audits/AUDIT-....md` | Projeto inicializado |
| `context` | `.orq/context/CONTEXT-....md` | Projeto inicializado; não exige auditoria |
| `plan` | `.orq/plans/PLAN-.../` | Pedido não vazio e ao menos uma auditoria |
| `status` | Nenhum | Projeto inicializado |
| `doctor` | Nenhum | Não exige projeto |

IDs usam UTC, microssegundos e sufixo aleatório. O caminho da raiz e os nomes de arquivos
podem aparecer nos relatórios. Revise-os antes de compartilhar.

## Pedidos longos

Crie um arquivo UTF-8 de até 100000 bytes e execute:

```bash
orq plan --path /caminho/do/projeto --request-file /caminho/do/pedido.txt
```

Não combine `--request-file` com um pedido posicional. O arquivo é escolhido explicitamente por
você e pode estar fora do projeto. Seu conteúdo será copiado para `REQUEST.md`; não inclua segredos.

## Saída JSON

Use a saída JSON para obter caminhos sem interpretar mensagens humanas:

```bash
orq plan --path /caminho/do/projeto --json "Planejar testes"
orq status /caminho/do/projeto --json
```

Chaves principais:

- `init`: `project`, `vault`.
- `audit` e `context`: `report`; contexto também tem `notes` e `characters`.
- `plan`: `plan_dir`, `plan_id`, `status` (`draft`).
- `status`: `project`, `privacy`, `autonomy`, `vault`, `counts`, `latest`, `agent_execution` (`false`).

JSON é emitido apenas em sucesso. Erros continuam como texto em `stderr` com código não zero.
O último artefato é determinado pela ordem dos nomes. Se você renomear os arquivos manualmente,
essa ordem pode deixar de representar a cronologia. `status` não valida o conteúdo dos artefatos.

## Códigos de saída

| Código | Significado |
|---|---|
| 0 | Operação concluída |
| 1 | Erro de configuração, arquivo ou requisito local |
| 2 | Argumentos inválidos, emitido por argparse |
| 130 | Interrupção por teclado durante a operação |

`doctor` exige Python 3.11+ e Git para retornar 0; ausência das CLIs de IA é apenas informativa.

## Recursos futuros

`validate`, `approve`, `run`, `review`, `integrate` e `report` pertencem ao roadmap.
Eles não são comandos desta versão. Um arquivo `PLAN.md` com a palavra “approved” não habilita execução.
