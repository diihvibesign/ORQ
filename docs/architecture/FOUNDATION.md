# Contratos da fundação

A especificação do produto define o destino. Este documento registra as interfaces implementadas.

## Dependências

`CLI -> Core / Audit / Context / Planner`; `Audit / Context / Planner -> Core`; `Planner -> Context`.
O Core usa somente a biblioteca padrão do Python. Não importa ferramentas de fornecedores.
Mantemos `audit.py` e `planner.py` existentes para evitar migração estrutural sem benefício imediato.
Novos módulos surgem quando houver responsabilidade implementada, não como diretórios vazios.

## Interfaces implementadas

| Interface | Entrada | Saída / efeito |
|---|---|---|
| Project.load | Raiz do projeto | Raiz resolvida e dicionário TOML validado; sem escrever |
| Project.initialize | Raiz existente ou nova | Configuração e notas ausentes criadas; conteúdo existente preservado |
| Project.path | Caminho relativo | Caminho validado; rejeita absolutos, `..` e links simbólicos |
| Project.vault | Projeto validado | Caminho do Vault configurado |
| new_id | Prefixo de entidade | UTC com microssegundos e sufixo UUID; não depende de contador compartilhado |
| transition | Tipo, estado atual e destino | Valida transição; não persiste nem autoriza execução |
| run_audit | Raiz inicializada | Caminho de relatório Markdown; não chama IA |
| collect_context | Projeto e consulta opcional | Notas priorizadas, manifesto e motivos de omissão; sem transmissão |
| create_plan | Raiz inicializada e pedido não vazio | Pasta com REQUEST, CONTEXT, PLAN e índice TASKS; estado draft |
| main | Argumentos CLI opcionais | Código 0 em sucesso, 1 em erro operacional, 2 em sintaxe inválida e 130 em interrupção |

Configuração de contexto ausente em projetos antigos assume `knowledge` e `00-Home/ORQ-Home.md`.
Versão de contexto diferente de 1, campos obrigatórios ausentes e tipos incorretos são rejeitados.
Erros TOML não reproduzem o conteúdo da configuração na mensagem.

`init` é repetível e preserva notas; não é uma transação integral. Falhas de disco podem deixar
arquivos iniciais incompletos, e uma nova execução completa os destinos ausentes. Não há suporte
à inicialização concorrente. As verificações de caminho protegem o uso local normal, mas não
constituem sandbox nem proteção contra um processo hostil trocando links durante a operação.

## Contratos a implementar

- **Plan/Task schema:** JSON versionado para dados verificáveis, com Markdown como apresentação.
  O schema exato e sua validação pertencem à fase 4; o pacote de rascunho atual não é executável.
- **Governança:** validação pura seguida de aprovação vinculada ao conteúdo canônico do plano,
  tarefas e permissões. Uma função de transição não é uma autorização.
- **Adapter:** capacidades detectadas, pedido delimitado, resultado com status e erros,
  timeout/cancelamento. Argumentos e autenticação devem ser verificados na ferramenta real.
- **Executor/Storage:** eventos e estados duráveis com recuperação; preparar o ambiente somente
  após conferir aprovação e integridade. Definir protocolo de gravação atômica nessa fase.
- **Review:** validação independente de afirmações do agente, diffs e critérios do plano.

## Fonte do conhecimento

`knowledge/`: conhecimento duradouro. `.orq/`: configuração e artefatos operacionais.
`docs/`: documentação do próprio ORQ. Não duplicar notas privadas do projeto de laboratório aqui.
O índice gerado usa links relativos do Obsidian e não exige plugins ou serviços em nuvem.

## Adaptações da versão 0.2

`context.py` concentra seleção lexical e filtros. O índice tem prioridade, seguido por
coincidências da consulta nos caminhos e conteúdo. Limites e exclusões são validados pelo Core.
A função antiga `collect_vault_context` permanece como interface de compatibilidade no planner.
A CLI oferece JSON em sucesso; erros operacionais permanecem em stderr.

A arquitetura física usa módulos pequenos enquanto essas responsabilidades couberem neles.
A migração para pacotes maiores da especificação ocorrerá quando a implementação justificar.
