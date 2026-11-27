# Solução de problemas

[Voltar ao README](../../README.md)

| Sintoma | Ação |
|---|---|
| `orq: command not found` | Rode o executável `.venv/bin/orq` dentro da instalação e confira `PATH`; veja instalação |
| `No module named venv` ou falha em ensurepip | Instale `python3-venv` compatível com o Python usado |
| Python abaixo de 3.11 | Use um interpretador compatível; o ORQ usa `tomllib` |
| Projeto não inicializado | Execute `orq init /caminho/correto` |
| Nenhuma auditoria encontrada | Execute `orq audit /caminho/correto` antes de `plan` |
| TOML inválido | Revise aspas, nomes de seções e tipos de `.orq/config.toml` |
| Caminho precisa ser relativo | Use `vault_path = "knowledge"`; caminhos do Vault não podem conter `..` |
| Link simbólico não permitido | Use diretórios reais dentro do projeto para Vault e estado do ORQ |
| Arquivo esperado / Diretório esperado | Confira se algum destino foi criado como arquivo quando deveria ser pasta |
| Vault sem notas | Preencha o Vault configurado e confira `context.exclude` |
| Nota omitida por possível segredo | Revise a nota localmente; retire credenciais do conhecimento compartilhável e gere outro pacote |
| Contexto truncado | Leia o manifesto; melhore a consulta ou ajuste os limites documentados |
| Pacote antigo | Atualize a auditoria após mudar código ou notas e execute `plan` novamente |
| A IA não foi acionada | Esperado na 0.2: o pacote é local e o planejamento com IA é manual |
| Não existem tarefas em execução | Esperado: não há executor ou integração com agentes nesta versão |

## Verificar a instalação correta

```bash
command -v orq
orq --version
orq --help
orq doctor
```

Se houver múltiplas instalações, use o caminho absoluto da desejada. Não sobrescreva links sem
conferir o destino. Um link para um ambiente virtual removido precisa ser corrigido manualmente.

## Diagnóstico de desenvolvimento

```bash
python3 scripts/check.py
```

Ao relatar um problema, informe comando, código de saída, versão do ORQ/Python e um exemplo
mínimo fictício. Não anexe transcrições completas, credenciais, pacotes privados ou o Vault inteiro.
