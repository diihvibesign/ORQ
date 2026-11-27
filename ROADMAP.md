# Roteiro do ORQ até a versão 1.0

A especificação original continua sendo a referência. O [mapa de atendimento](docs/specifications/IMPLEMENTATION-STATUS.md)
registra as lacunas. A entrega atual é 0.2.0 alpha, preparada para uso local e hospedagem do desenvolvimento.

| Fase | Entrega | Estado real | Critério restante |
|---|---|---|---|
| 0 | Especificação e contratos | Parcial | Fechar contratos de dados e execução ao implementar cada componente |
| 1 | Core e CLI | Fundação implementada | Eventos, coordenação operacional e persistência ainda necessários |
| 2 | Auditoria | Parcial | Análise de dependências e riscos, cobertura de inventários mais amplos |
| 3 | Context Engine | Parcial | Relevância semântica, contexto de código e avaliação de qualidade de seleção |
| 4 | Planning Engine | Pacote local pronto | IA gerando plano e tarefas em schema verificável |
| 5 | Governança | Pendente | Validar dependências, escopo, aprovação e integridade |
| 6 | Adaptadores | Pendente | Verificar interfaces reais; implementar disponibilidade, timeout e cancelamento |
| 7 | Execução | Pendente | Somente tarefas aprovadas; eventos duráveis e recuperação |
| 8 | Isolamento | Pendente | Worktrees, limites de processo e concorrência controlada |
| 9 | Revisão e integração | Pendente | Diffs, testes, revisão independente e integração autorizada |
| 10 | Release 1.0 | Pendente | Fluxo real completo, testes de falha e interrupção, documentação e revisão de publicação |

## Entrega 0.2.0

- Instalação independente dos projetos administrados e diagnóstico local.
- Vault Markdown, inventário, consulta lexical e pacote de rascunho.
- Manifesto de omissões, limites de contexto e filtros heurísticos.
- Pedidos em arquivo e saída JSON para scripts.
- Modelos de plano, tarefa e relatório para trabalho manual.
- Guias de adoção, retomada, privacidade e preparação do remoto.
- Testes, demo, empacotamento e CI preparada; direitos reservados.

## Próxima entrega funcional

Definir schema versionado para plano e tarefas; validar dependências, caminhos e critérios.
Implementar aprovação persistente vinculada ao conteúdo. Só depois habilitar agentes para executar.
A integração com cada fornecedor exige verificar capacidades e interfaces no ambiente real.

## Regra de avanço

Cada entrega deve ter comportamento, validação e documentação. Não reconstruir o que já funciona
sem motivo técnico. Não marcar recursos planejados como concluídos. Atualizar a especificação
por decisões justificadas, preservando o registro original.
