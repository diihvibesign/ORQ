# Configuração e privacidade do projeto

[Voltar ao README](../../README.md)

Cada projeto administrado tem `.orq/config.toml`. O código do ORQ não precisa ser copiado para ele.
`init` cria a configuração padrão e não a sobrescreve em execuções posteriores.

## Exemplo de configuração completa

```toml
[project]
name = "meu-projeto"
context_version = 1

[privacy]
profile = "consumer"
send_entire_repository = false
exclude_secrets = true
store_full_agent_transcripts = false

[autonomy]
mode = "approved_plan"
require_plan_approval = true
allow_approved_tasks_to_run = true
allow_agent_merge = false
allow_agent_push = false

[execution]
parallel_tasks = false
isolate_worktrees = true
require_task_file_scope = true

[context]
vault_path = "knowledge"
index_file = "00-Home/ORQ-Home.md"
max_notes = 30
max_chars = 40000
max_file_chars = 12000
exclude = ["clientes/*", "**/clientes/*", "rascunhos/*"]
```

Os três limites e `exclude` são opcionais; os padrões acima são usados quando ausentes.
Os demais campos são obrigatórios, salvo `[context]`, que tem valores compatíveis com projetos antigos.

## O que já tem efeito

- `project.name`: nome local; `context_version` deve ser `1`.
- `context.vault_path`: caminho relativo ao projeto; não pode usar `.orq`, `.git` ou `.venv`.
- `context.index_file`: caminho relativo ao Vault. O índice tem prioridade, se existir e passar nos filtros.
- `max_notes`: entre 1 e 100 notas; `max_chars`: entre 1 e 200000 caracteres nas seções das notas.
- `max_file_chars`: entre 1 e 50000 caracteres de conteúdo por nota.
- `exclude`: padrões glob comparados com o caminho relativo ao Vault usando `fnmatch`.
  Para abranger uma pasta na raiz e em níveis internos, inclua ambos os padrões, como no exemplo.

O limite total do contexto refere-se às seções das notas, incluindo seus cabeçalhos. O manifesto,
a auditoria e o restante do pacote têm limites separados. Não é um limite exato de tokens.
A auditoria incluída em `CONTEXT.md` é limitada a 12000 caracteres.
Notas maiores que 1 MiB não são lidas. A seleção examina no máximo 5000 entradas de arquivos;
diretórios e arquivos simbólicos não são seguidos, e pastas ocultas são ignoradas.

A ordem de seleção é: índice, maior coincidência de palavras do pedido nos caminhos e conteúdo,
e ordem alfabética em empates. Sem consulta, a ordem após o índice é alfabética.

Exclusões padrão adicionais: notas ocultas, pastas `private/`, nomes terminados em `.secret.md`
e notas com indicadores reconhecidos de credenciais. O manifesto informa omissões e truncamentos.
Os filtros são heurísticos; veja [SECURITY](../../SECURITY.md).

## Políticas declaradas para o produto futuro

As seções `privacy`, `autonomy` e `execution` são validadas quanto a tipo. O perfil suportado é
`consumer` e o modo suportado é `approved_plan`. **Elas ainda não controlam execução externa.**
Não há adaptadores, aprovação persistente, sandbox, despacho, merge ou push nesta versão.
Alterar um booleano não habilita esses recursos. Os filtros locais aplicam-se independentemente
de `exclude_secrets`; a opção não permite desabilitar os filtros implementados.

## Mudar o Vault

Altere `vault_path` e/ou `index_file` no TOML e execute `orq init` novamente. O ORQ cria o que
faltar no destino novo, mas não move nem apaga as notas do destino antigo. Migre o conteúdo
manualmente depois de fazer backup. Caminhos absolutos, `..` e links simbólicos são rejeitados.

## Git e notas privadas

No projeto administrado, use uma destas opções:

- Documentação compartilhada: versione `knowledge/` somente após revisar conteúdo e permissões.
- Documentação privada: mantenha `knowledge/` e `.orq/` fora do remoto.

Para uma política compartilhada, adicione ao `.gitignore` do próprio projeto:

```gitignore
/.orq/
/knowledge/
/.orq-worktrees/
```

Se `knowledge/` deve ser compartilhado, não inclua essa linha.
Para exclusão somente na sua máquina, adicione os padrões ao arquivo indicado por:

```bash
git -C /caminho/do/projeto rev-parse --git-path info/exclude
```

O arquivo pode ficar em um local diferente em worktrees. Não assuma que `.git` é sempre uma pasta.
Regras de ignore não removem arquivos já rastreados. Confira `git ls-files .orq knowledge` e
revise os arquivos antes do próximo commit. O ORQ não altera o índice ou o histórico do seu projeto.
