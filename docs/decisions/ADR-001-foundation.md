# ADR-001 — Consolidar o código existente

- Data: 2026-11-26
- Estado: adotada para a fundação
- Contexto: o código anterior de CLI, auditoria e pacote de planejamento permaneceu no disco.
  A especificação já estava salva, mas não havia testes automatizados nem repositório Git local.
- Decisão: preservar os comandos e a especificação; extrair configuração e caminhos para o Core;
  corrigir falhas conhecidas; gerar o Vault pelo init; usar unittest sem dependências externas.
- Alternativas: reconstruir o pacote inteiro ou continuar duplicando validações na CLI e motores.
- Consequências: migração incremental, compatibilidade com a configuração anterior e testes locais
  repetíveis. Contexto semântico, schema de planos, aprovação, eventos e execução continuam pendentes.
- Privacidade: nenhuma chamada de provedor é necessária para validar a fundação.
