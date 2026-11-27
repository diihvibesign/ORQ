# Exemplos

[Voltar ao README](../README.md)

## Projeto Python fictício

`python-project/` contém uma função simples e dois testes de orçamento. Não depende de pacotes externos.
Para executar os testes manualmente:

```bash
cd examples/python-project
python3 -m unittest discover -s tests -v
```

Para criar um projeto de demonstração, inicializar o Vault e gerar todos os artefatos a partir
da raiz do repositório do ORQ:

```bash
python3 scripts/demo.py
```

O demo copia os arquivos fictícios para uma pasta temporária nova. Não modifica `orq-lab` nem
repositórios existentes. A pasta é preservada para inspeção; você pode removê-la quando terminar.
Os caminhos de auditoria, contexto e plano aparecem na saída.

Exemplo de nota de objetivo usada no demo:

```markdown
# Calculadora de orçamento

Objetivo: somar itens inteiros em um orçamento local.
Usuário: pessoa que organiza despesas sem serviço externo.
Escopo: função simples e testes. Sem rede, banco de dados ou autenticação.
Critério: soma correta para lista vazia, múltiplos itens e valores negativos.
```

## Modelos manuais

- [Plano](templates/PLAN.md)
- [Tarefa](templates/TASK.md)
- [Relatório](templates/REPORT.md)

Copie-os para o pacote pertinente e preencha os campos. São modelos Markdown para condução
manual; não acionam execução nem representam aprovação persistente pelo ORQ.
