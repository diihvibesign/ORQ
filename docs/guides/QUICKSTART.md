# Primeiro projeto

[Voltar ao README](../../README.md)

## 1. Escolha o projeto

Use um repositório existente ou uma pasta nova. O exemplo abaixo cria um laboratório em `~/Projetos`:

```bash
orq init "$HOME/Projetos/meu-projeto"
```

O ORQ cria configuração e notas que estiverem ausentes. Não sobrescreve o conteúdo existente.
Não é necessário o projeto já possuir Git, código, testes ou uma ferramenta de IA.

## 2. Escreva o contexto mínimo

Abra `~/Projetos/meu-projeto/knowledge` como pasta/cofre no Obsidian, ou use seu editor.
Preencha pelo menos:

- `01-Project/PROJECT.md`: problema, usuários, objetivo e escopo.
- `02-Requirements/REQUIREMENTS.md`: requisitos e como comprovar cada resultado.
- `03-Architecture/ARCHITECTURE.md`: tecnologias e componentes conhecidos; registre dúvidas como dúvidas.
- `01-Project/CONVENTIONS.md`: padrões, comando dos testes e arquivos que precisam ser preservados.

Notas vazias ou genéricas produzem pacotes de planejamento pouco úteis.
Não coloque credenciais nas notas. Há um [exemplo preenchido](../../examples/README.md).

## 3. Audite e selecione o contexto

```bash
orq audit "$HOME/Projetos/meu-projeto"
orq context --path "$HOME/Projetos/meu-projeto" --query "cadastro e autenticação"
```

Abra os arquivos cujos caminhos foram impressos. A auditoria é estrutural; não representa uma
revisão completa de código. O manifesto de contexto informa as notas omitidas e trechos truncados.

## 4. Prepare um pedido concreto

```bash
orq plan --path "$HOME/Projetos/meu-projeto" \
  "Planejar cadastro e autenticação. Identificar dúvidas, dependências, arquivos envolvidos e critérios de aceitação. Não implementar ainda."
```

O comando usa a auditoria mais recente e gera uma pasta nova em `.orq/plans/` contendo:

- `REQUEST.md`: seu pedido original.
- `CONTEXT.md`: auditoria e notas selecionadas com limites de tamanho.
- `PLAN.md`: instruções e modelo para o planejamento.
- `TASKS/README.md`: espaço para o índice das tarefas propostas.

Não há aprovação ou execução automática.

## 5. Continue com sua IA e retome depois

Revise os arquivos antes de fornecer qualquer conteúdo a uma ferramenta externa.
Use o [fluxo de trabalho](WORKFLOW.md) para elaborar plano e tarefas manualmente.
Ao voltar ao projeto:

```bash
orq status "$HOME/Projetos/meu-projeto"
```

O caminho do último pacote aparece na saída. Leia o pacote antes de iniciar outro.
Se o código ou as notas mudaram, execute nova auditoria e prepare outro pacote.

## 6. Proteja as notas no Git

O ORQ não decide se a documentação do seu projeto é pública.
Escolha se irá versionar `knowledge/` e mantenha `.orq/` fora do remoto por padrão.
Veja as [opções de configuração e exclusão local](CONFIGURATION.md#git-e-notas-privadas).
