# Atendimento à especificação — versão 0.2.0

[Especificação original](ORQ-TECHNICAL-SPEC.md) · [README](../../README.md)

A especificação 0.1.0 define o destino 1.0.0. Este mapa descreve a implementação atual;
a existência de uma configuração, modelo Markdown ou teste isolado não comprova uma capacidade completa.

| Seção | Requisito | Situação e evidência |
|---|---|---|
| 1 | Ciclo completo de desenvolvimento | Parcial: preparação local; sem orquestração automática |
| 2.1 | Independência de fornecedores | Core sem SDK ou cliente de fornecedor; adaptadores ainda ausentes |
| 2.2 | Governança | Política declarada; sem execução, aprovação persistente ou fiscalização de agentes |
| 2.3 | Contexto mínimo | Parcial: orçamento, consulta lexical, exclusões e manifesto; exige revisão humana |
| 2.4 | Isolamento de tarefas | Pendente: não há executor nem worktrees automáticos |
| 2.5 | Rastreabilidade operacional | Parcial: IDs e artefatos; sem eventos e histórico de processos |
| 2.6 | Modularidade | Core, auditoria, contexto, pacote de planejamento e CLI separados; testes locais |
| 2.7 | Privacidade | Operação local e filtros heurísticos; não garante ausência de segredos ou retenção zero externa |
| 3.1 | CLI | Disponíveis init, doctor, audit, context, plan, status; demais comandos pendentes |
| 3.2 | Core | Parcial: configuração, projetos, IDs e validação de transições; faltam eventos e coordenação durável |
| 3.3 | Audit Engine | Parcial: inventário, tecnologias indicadas, Git, notas e indicadores de testes; sem análise detalhada de dependências |
| 3.4 | Context Engine | Parcial: notas por consulta, limites e exclusões; sem interpretação semântica ou seleção de código-fonte |
| 3.5 | Planning Engine | Parcial: pacote de rascunho e modelos; plano por IA e tarefas verificáveis ainda manuais |
| 3.6 | Governance Engine | Pendente |
| 3.7 | Agent Adapters | Pendente; doctor apenas encontra executáveis |
| 3.8 | Execution Engine | Pendente |
| 3.9 | Review Engine | Pendente; revisão manual documentada |
| 3.10 | Storage | Parcial: TOML e Markdown locais; sem transações e recuperação de execução |
| 4 | Fluxo operacional oficial | Início local disponível; etapas de aprovação/execução/integração manuais |
| 5 | Modelo de tarefas | Modelo Markdown completo para uso manual; sem validação estruturada |
| 6 | Estados operacionais | Regras de transição testadas; não conectadas a um executor ou persistência |
| 7 | Segurança e autonomia | Parcial: caminhos e filtros; políticas de processos ainda não implementadas |
| 8 | Estrutura | Adaptada incrementalmente; audit.py/planner.py preservados, context.py acrescentado |
| 9 | Requisitos não funcionais | Parcial: Python 3.11+, TOML validado, dependências mínimas; tipagem completa, logs e recuperação pendentes |
| 10 | Qualidade | Testes locais, demo, verificação documental e CI preparada; não cobre os cenários de agentes ainda inexistentes |
| 11 | Escopo 1.0 | Não concluído; recursos externos ao escopo continuam excluídos |
| 12 | Conclusão 1.0 | Não atendida; não criar tag v1.0.0 |
| 13 | Publicação | Base preparada, direitos reservados e guia; nenhum remoto criado ou envio realizado por esta preparação |

## Evidências reproduzíveis

```bash
python3 scripts/check.py
python3 scripts/demo.py
```

Os testes exercitam fluxo local, configuração, caminhos, exclusões, consulta lexical, limites,
pedidos por arquivo, saída JSON e indicadores Python/JS. A CI foi preparada para testar múltiplas
versões e empacotamento, mas o resultado remoto depende de execução após o envio.

## Decisões de adaptação

Preservamos o núcleo existente em vez de reescrever módulos funcionais. O uso inicial disponível
é um kit local de preparação para desenvolvimento assistido, com passagem manual para as IAs.
Essa entrega não substitui os requisitos pendentes da 1.0. Veja a [ADR-002](../decisions/ADR-002-repository.md).
