# Preparar e enviar para um repositório remoto

[Voltar ao README](../../README.md)

O código está preparado para hospedagem, mas esta etapa não cria nem publica um remoto.
A versão atual é **0.2.0 alpha**, não 1.0. A especificação original previa publicar a 1.0 após
consolidação; a preparação da base atual foi antecipada a pedido do titular, sem declarar o
produto final concluído. Escolha conscientemente se quer hospedar o desenvolvimento antes da 1.0.

## Antes de enviar

1. Confira a visibilidade do repositório e quais arquivos deseja compartilhar.
2. Confirme os direitos reservados registrados em `LICENSE`; não anuncie o projeto como open source.
3. Execute `python3 scripts/check.py` e `python3 scripts/demo.py`.
4. Confira `git status`, `git diff` e `git ls-files`.
5. Revise também o histórico Git: regras de ignore não removem segredos já registrados.
6. Confira a identidade do autor de commits. Nome e e-mail podem ficar visíveis no histórico.
7. Confirme que não há `.venv/`, pacotes `.orq/`, notas privadas, tokens ou dados de projetos reais.

Não foi incorporado código do repositório que inspirou a conversa. O código desta preparação é
local ao ORQ. Antes de incorporar dependências ou trechos de terceiros, registre origem e condições.

## Criar o remoto

Crie um repositório vazio na sua conta, com nome e visibilidade escolhidos por você.
Use a URL real fornecida pelo serviço, sem copiar uma URL fictícia deste guia.
O trecho abaixo solicita a URL interativamente:

```bash
cd /caminho/do/orq
git status
read -r -p "URL Git do repositório criado: " ORQ_REMOTE_URL
git remote add origin "$ORQ_REMOTE_URL"
git remote -v
```

Se `origin` já existir, confira-o antes de alterar. Não substitua ou force o remoto automaticamente.
O envio, quando você decidir publicar, é:

```bash
git push -u origin main
```

Execute por sua decisão após revisar os arquivos e o histórico. Não é preciso tag para começar
a hospedar o desenvolvimento. Não crie `v1.0.0` enquanto os critérios da especificação estiverem pendentes.

## CI preparada

O workflow em `.github/workflows/ci.yml` executa testes e exemplo em Python 3.11, 3.12 e 3.13,
verifica links internos e cria wheel/sdist com instalação em ambiente isolado.
Ele roda em `push` e `pull_request`, com permissão de conteúdo somente leitura e sem segredos de IA.
A CI não publica pacotes ou releases. Sua execução no GitHub só pode ser confirmada depois do envio.

Referências oficiais para manutenção das actions:
[checkout](https://github.com/actions/checkout) e [setup-python](https://github.com/actions/setup-python).

## Pacote para transferência

O ZIP da preparação contém código, exemplos e documentação. Não contém `.git`, ambientes virtuais
ou dados privados de projetos. Para manter histórico entre máquinas, transfira o repositório por Git
ou crie um bundle local. Extrair o ZIP por si só não restaura o histórico Git.
