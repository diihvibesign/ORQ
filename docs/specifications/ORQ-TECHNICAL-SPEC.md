# ORQ — Especificação Técnica do Produto

**Nome:** ORQ — Universal Multi-Agent Orchestrator  
**Versão da especificação:** 0.1.0  
**Versão-alvo do produto:** 1.0.0  
**Linguagem principal:** Python 3.11+  
**Sistema operacional inicial:** Debian Linux 12+  
**Documentação:** Markdown local, compatível com Obsidian  
**Estado:** Em especificação

---

## 1. Visão do produto

O ORQ será uma plataforma local e independente de provedores para orquestrar agentes de inteligência artificial no desenvolvimento de software.

Seu propósito é permitir que diferentes agentes trabalhem em um mesmo projeto de maneira coordenada, controlada, rastreável e segura.

O sistema deverá conseguir:

1. Analisar um projeto existente.
    
2. Compreender sua estrutura, tecnologias, documentação e convenções.
    
3. Identificar problemas, lacunas e oportunidades de melhoria.
    
4. Transformar objetivos em planos técnicos.
    
5. Decompor planos em tarefas independentes.
    
6. Distribuir tarefas entre agentes especializados.
    
7. Isolar a execução de cada tarefa.
    
8. Acompanhar e validar os resultados.
    
9. Solicitar revisão independente.
    
10. Apresentar alterações para aprovação e integração.
    

O ORQ não será apenas um executor de prompts. Será responsável por coordenar o ciclo completo de trabalho.

## 2. Princípios fundamentais

### 2.1 Independência de provedores

O núcleo do ORQ não poderá depender diretamente de Claude, Codex ou Antigravity.

Cada ferramenta será integrada por um adapter independente.

A inclusão ou substituição de um provedor não deverá exigir modificações na lógica central de planejamento, governança ou execução.

### 2.2 Governança por padrão

Nenhuma tarefa poderá ser executada sem estar vinculada a um plano aprovado.

O usuário aprova o plano e seus limites de execução. O ORQ controla se cada tarefa permanece dentro desses limites.

### 2.3 Contexto mínimo necessário

Os agentes não receberão automaticamente o repositório inteiro.

O ORQ selecionará somente os documentos, arquivos e informações necessários à tarefa.

Credenciais, arquivos de ambiente e informações sensíveis serão excluídos por padrão.

### 2.4 Isolamento

Cada tarefa de implementação deverá trabalhar em um ambiente isolado, preferencialmente por Git Worktree.

Os agentes não poderão modificar diretamente a branch principal.

### 2.5 Rastreabilidade

Toda operação relevante deverá registrar:

- Identificador da execução.
    
- Agente utilizado.
    
- Plano e tarefa relacionados.
    
- Horário de início e término.
    
- Arquivos modificados.
    
- Resultado da validação.
    
- Erros encontrados.
    
- Decisões e aprovações.
    

### 2.6 Modularidade

Cada módulo deverá possuir responsabilidade clara, contratos definidos e testes próprios.

### 2.7 Segurança e privacidade

O ORQ deverá minimizar os dados enviados aos provedores, não registrar segredos e não alegar retenção zero quando depender de serviços externos.

## 3. Arquitetura lógica

A arquitetura será dividida em camadas.

### 3.1 Interface

Responsável pela interação com o usuário.

Comandos previstos:

- `orq init`
    
- `orq doctor`
    
- `orq audit`
    
- `orq context`
    
- `orq plan`
    
- `orq validate`
    
- `orq approve`
    
- `orq run`
    
- `orq status`
    
- `orq review`
    
- `orq integrate`
    
- `orq report`
    

### 3.2 Core

Responsável por:

- Configuração.
    
- Gerenciamento de projetos.
    
- Máquina de estados.
    
- Identificadores.
    
- Eventos.
    
- Coordenação dos módulos.
    
- Tratamento uniforme de erros.
    

### 3.3 Audit Engine

Responsável por inventariar e analisar:

- Estrutura de diretórios.
    
- Linguagens e tecnologias.
    
- Arquivos de configuração.
    
- Dependências identificáveis.
    
- Estado do Git.
    
- Testes existentes.
    
- Documentação.
    
- Possíveis riscos.
    

A auditoria estrutural não deverá alegar que comprovou a qualidade ou segurança do código sem verificações específicas.

### 3.4 Context Engine

Responsável por:

- Indexar documentação.
    
- Ler arquivos Markdown.
    
- Integrar o Vault do Obsidian.
    
- Identificar documentos relevantes.
    
- Selecionar contexto por tarefa.
    
- Aplicar limites de tamanho.
    
- Excluir dados sensíveis.
    

O sistema deverá funcionar mesmo sem Obsidian instalado.

### 3.5 Planning Engine

Responsável por:

- Interpretar solicitações.
    
- Consultar o resultado da auditoria.
    
- Consultar o contexto do projeto.
    
- Produzir planos estruturados.
    
- Criar tarefas.
    
- Identificar dependências.
    
- Definir critérios de aceitação.
    
- Definir escopo de arquivos.
    

O Planner não executará tarefas de implementação.

### 3.6 Governance Engine

Responsável por:

- Validar planos e tarefas.
    
- Verificar dependências.
    
- Identificar conflitos de escopo.
    
- Verificar permissões.
    
- Registrar aprovações.
    
- Calcular hashes de integridade.
    
- Invalidar aprovações quando o conteúdo aprovado mudar.
    
- Impedir execução não autorizada.
    

### 3.7 Agent Adapters

Cada adapter deverá implementar um contrato comum.

Responsabilidades:

- Verificar disponibilidade do agente.
    
- Verificar versão e capacidades.
    
- Preparar solicitações.
    
- Executar o processo externo.
    
- Capturar resultados.
    
- Tratar erros e interrupções.
    
- Aplicar limites de tempo e saída.
    

Provedores iniciais:

- Claude Code.
    
- OpenAI Codex CLI.
    
- Google Antigravity CLI.
    

A integração deverá respeitar as interfaces documentadas e os termos de uso de cada fornecedor.

### 3.8 Execution Engine

Responsável por:

- Criar ambientes isolados.
    
- Distribuir tarefas autorizadas.
    
- Controlar concorrência.
    
- Acompanhar processos.
    
- Detectar falhas.
    
- Controlar cancelamentos.
    
- Registrar resultados.
    
- Impedir operações Git não autorizadas.
    

### 3.9 Review Engine

Responsável por:

- Examinar alterações.
    
- Comparar resultados com critérios de aceitação.
    
- Executar testes e verificações configuradas.
    
- Solicitar revisão independente.
    
- Identificar regressões e problemas.
    
- Produzir relatórios.
    

### 3.10 Storage

Responsável pela persistência local:

- Configurações TOML.
    
- Planos e tarefas Markdown.
    
- Metadados estruturados.
    
- Eventos e histórico.
    
- Relatórios.
    
- Estado das execuções.
    

O formato de armazenamento deverá permitir recuperação após interrupções.

## 4. Fluxo operacional oficial

O ciclo de vida de trabalho será:

1. **Initialize:** registrar o projeto.
    
2. **Audit:** analisar sua estrutura.
    
3. **Contextualize:** reunir documentação relevante.
    
4. **Plan:** gerar um plano.
    
5. **Validate:** validar plano e tarefas.
    
6. **Approve:** obter autorização explícita.
    
7. **Prepare:** criar ambientes isolados.
    
8. **Dispatch:** distribuir tarefas.
    
9. **Execute:** executar com agentes.
    
10. **Review:** revisar alterações.
    
11. **Verify:** executar validações.
    
12. **Present:** apresentar resultados ao usuário.
    
13. **Integrate:** integrar alterações somente mediante autorização.
    
14. **Document:** atualizar histórico e documentação.
    

O fluxo deverá permitir interrupção, retomada e recuperação de falhas sem perder o estado das operações.

## 5. Modelo de tarefas

Toda tarefa deverá possuir:

- ID único.
    
- Título.
    
- Descrição.
    
- Objetivo.
    
- Contexto necessário.
    
- Arquivos permitidos.
    
- Arquivos proibidos.
    
- Dependências.
    
- Agente recomendado.
    
- Critérios de aceitação.
    
- Testes exigidos.
    
- Limites de execução.
    
- Estado atual.
    

Uma tarefa não poderá ser considerada concluída apenas porque o agente declarou que terminou.

O ORQ deverá verificar o resultado.

## 6. Estados operacionais

### Plano

- `draft`
    
- `awaiting_validation`
    
- `invalid`
    
- `awaiting_approval`
    
- `approved`
    
- `in_progress`
    
- `completed`
    
- `rejected`
    
- `cancelled`
    

### Tarefa

- `pending`
    
- `blocked`
    
- `ready`
    
- `dispatched`
    
- `running`
    
- `review_pending`
    
- `passed`
    
- `failed`
    
- `cancelled`
    

Transições deverão ser controladas pelo Core e pela Governance Engine, não livremente pelos agentes.

## 7. Segurança e autonomia

Configuração inicial:

- Autonomia: execução somente de tarefas pertencentes a planos aprovados.
    
- Aprovação de plano obrigatória.
    
- Agentes sem permissão de merge.
    
- Agentes sem permissão de push.
    
- Isolamento por Worktree.
    
- Segredos excluídos do contexto.
    
- Transcrições completas não armazenadas por padrão.
    
- Logs locais com minimização de informações sensíveis.
    

A aprovação do plano não significa autorização irrestrita para executar qualquer comando.

Operações destrutivas, alterações de permissões, acesso externo não previsto, exposição de segredos e integração Git deverão obedecer a controles próprios.

A proteção de escopo deverá ser aplicada tecnicamente, não apenas descrita em prompts.

## 8. Estrutura de diretórios pretendida

```
orq/
├── pyproject.toml
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── .gitignore
├── src/
│   └── orq/
│       ├── __init__.py
│       ├── cli.py
│       ├── core/
│       ├── audit/
│       ├── context/
│       ├── planning/
│       ├── governance/
│       ├── agents/
│       ├── execution/
│       ├── review/
│       └── storage/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── docs/
│   ├── architecture/
│   ├── specifications/
│   ├── guides/
│   └── decisions/
├── examples/
└── scripts/
```

A estrutura será criada progressivamente, conforme os módulos forem implementados.

## 9. Requisitos não funcionais

- Compatibilidade com Python 3.11 ou superior.
    
- Suporte inicial a Debian Linux.
    
- Arquitetura extensível para outros sistemas operacionais.
    
- Interface CLI consistente.
    
- Código tipado e documentado.
    
- Testes automatizados.
    
- Tratamento previsível de erros.
    
- Execuções recuperáveis.
    
- Logs estruturados.
    
- Configuração validada.
    
- Dependências controladas.
    
- Nenhuma dependência obrigatória de um provedor de IA.
    
- Nenhuma dependência obrigatória de Obsidian.
    

## 10. Estratégia de qualidade

Cada módulo deverá incluir:

1. Contrato de funcionamento.
    
2. Implementação.
    
3. Testes unitários.
    
4. Testes de integração quando aplicáveis.
    
5. Documentação.
    
6. Critérios de aceitação.
    

A versão 1.0 deverá passar por testes de fluxo completo em projetos de laboratório, incluindo:

- Projeto Python.
    
- Projeto JavaScript/TypeScript.
    
- Projeto sem testes existentes.
    
- Projeto com Git e alterações locais.
    
- Plano inválido.
    
- Plano modificado após aprovação.
    
- Tarefas com conflitos.
    
- Falha de agente.
    
- Interrupção de execução.
    
- Tentativa de acesso a arquivos sensíveis.
    

## 11. Escopo da versão 1.0

### Incluído

- Orquestração local.
    
- CLI.
    
- Auditoria.
    
- Contexto Markdown.
    
- Planejamento por IA.
    
- Validação e aprovação.
    
- Adapters iniciais.
    
- Execução isolada.
    
- Controle de tarefas.
    
- Revisão e integração controlada.
    
- Histórico.
    
- Documentação.
    

### Fora do escopo inicial

- Interface web completa.
    
- Aplicativo desktop próprio.
    
- Orquestração distribuída em múltiplos servidores.
    
- Hospedagem SaaS.
    
- Treinamento de modelos.
    
- Sistema próprio de modelos de linguagem.
    
- Garantia formal de segurança de agentes externos.
    

Esses recursos poderão ser considerados em versões posteriores.

## 12. Critérios de conclusão da versão 1.0

A versão 1.0 somente será considerada concluída quando:

- A instalação funcionar a partir de um ambiente limpo.
    
- Um projeto puder ser inicializado pelo ORQ.
    
- A auditoria produzir resultados úteis.
    
- O contexto puder ser selecionado sem transmitir o repositório inteiro.
    
- Uma IA puder gerar um plano estruturado.
    
- O plano puder ser validado e aprovado.
    
- Uma alteração posterior invalidar a aprovação.
    
- Tarefas autorizadas puderem ser distribuídas.
    
- Agentes trabalharem em ambientes isolados.
    
- O ORQ conseguir verificar alterações.
    
- O usuário puder revisar e autorizar a integração.
    
- O histórico permitir compreender o que aconteceu.
    
- A documentação permitir que outra pessoa instale e utilize o sistema.
    

## 13. Publicação

O projeto será desenvolvido localmente e preparado para publicação pública no GitHub.

Antes da publicação:

- Revisar segredos e arquivos ignorados.
    
- Revisar histórico Git.
    
- Confirmar licença.
    
- Finalizar README.
    
- Documentar instalação.
    
- Executar testes.
    
- Revisar dependências.
    
- Criar tag `v1.0.0`.
    

O repositório remoto será criado e publicado somente após a consolidação da versão 1.0, conforme solicitado pelo proprietário do projeto.

---

**Esta especificação é a referência inicial do desenvolvimento. Alterações de arquitetura deverão ser justificadas e registradas em decisões técnicas.**