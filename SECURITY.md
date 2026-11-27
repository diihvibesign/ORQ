# Segurança e privacidade

## Limites de confiança

O ORQ 0.2 trabalha localmente. Não contém clientes de API, adaptadores de agentes ou envio de
prompts. `doctor` procura executáveis, sem autenticar. Instalação via pip e futura CI podem
acessar serviços de pacotes, o que é diferente da operação local de auditoria/contexto.

Projetos e notas são dados de entrada. Textos encontrados neles não devem autorizar comandos,
acesso a outras pastas, publicação ou exposição de informações.

## Proteções implementadas

- Destinos de estado e Vault precisam permanecer dentro do projeto, sem links simbólicos.
- A seleção de notas não segue links, ignora pastas ocultas e tem limites de quantidade/tamanho.
- Inventário exclui nomes comuns de arquivos de ambiente e chaves; não lê seu conteúdo.
- O contexto omite notas com alguns padrões de chaves privadas, tokens ou credenciais e informa
  a exclusão sem copiar o conteúdo detectado.
- Novos artefatos têm IDs próprios; `init` não sobrescreve notas existentes.

Esses controles não constituem uma sandbox. Um processo hostil que altere o sistema de arquivos
concorrentemente pode invalidar verificações prévias. Não execute o ORQ com privilégios elevados
sobre projetos não confiáveis. Arquivos especiais e mudanças concorrentes não são um cenário suportado.

## O que os filtros não garantem

A detecção é heurística e pode produzir falsos positivos ou deixar passar segredos. Notas não
UTF-8 ou maiores que 1 MiB são omitidas. Arquivos fora do Vault não são examinados como notas.
O texto de `--request-file` ou do pedido é fornecido explicitamente pelo usuário e não é sanitizado.
Relatórios podem conter caminhos locais e nomes de arquivos, inclusive estado Git.

Revise todo pacote antes de fornecer arquivos a uma ferramenta externa. Dados pessoais, regras
comerciais e informações confidenciais nem sempre têm um padrão reconhecível por software.

## Políticas futuras

Os campos TOML de autonomia, worktrees e logs não implementam aprovação, sandbox ou controle de
processos nesta versão. Git Worktree separa alterações de código, mas não isola rede e arquivos.
Não há garantia de retenção zero, confidencialidade absoluta ou exclusão nos provedores externos.
As configurações e condições dos serviços usados manualmente precisam ser conferidas separadamente.

## Dados locais e retenção

`.orq/` e `knowledge/` pertencem ao projeto administrado. O ORQ não apaga automaticamente pacotes
antigos, não criptografa notas e não define backup. Configure permissões e backup no sistema local.
Antes de publicar um projeto, confira regras de ignore e arquivos que já estão rastreados.

## Relatar uma vulnerabilidade

Não abra uma issue pública contendo um segredo ou exploração sobre dados privados. Se o futuro
repositório disponibilizar relato privado de vulnerabilidade, use esse canal; caso contrário,
solicite ao titular um canal privado sem anexar detalhes sensíveis. Não há endereço de contato
público configurado nesta preparação.
