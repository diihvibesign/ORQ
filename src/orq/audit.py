from datetime import datetime
from pathlib import Path
import os
import subprocess

from orq.core import Project, new_id

IGNORED_DIRS = {
    ".git", ".orq", ".venv", "venv", "__pycache__",
    "node_modules", "dist", "build", "target",
    ".next", ".nuxt", "coverage", "vendor"
}

SECRET_NAMES = {
    ".env", ".env.local", "id_rsa", "id_ed25519",
    "credentials.json", "service-account.json"
}

SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".tfstate"}

STACK_FILES = {
    "Python": {"pyproject.toml", "requirements.txt", "Pipfile"},
    "JavaScript/TypeScript": {"package.json", "tsconfig.json", "vite.config.ts"},
    "Rust": {"Cargo.toml"},
    "Go": {"go.mod"},
    "Java": {"pom.xml", "build.gradle"},
    "PHP": {"composer.json"},
    "Ruby": {"Gemfile"},
    "Docker": {"Dockerfile", "compose.yaml", "docker-compose.yml"},
}


def git_info(root):
    try:
        branch = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=root, capture_output=True, text=True, timeout=5
        )
        status = subprocess.run(
            ["git", "status", "--short"],
            cwd=root, capture_output=True, text=True, timeout=5
        )
        return (
            branch.stdout.strip() if branch.returncode == 0 else "(sem repositório Git)",
            (status.stdout.strip() or "(árvore limpa)") if status.returncode == 0 else "(indisponível)"
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return "(indisponível)", "(indisponível)"


def inspect_project(root):
    files = []
    secret_count = 0
    truncated = False

    for current, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = [
            d for d in dirs
            if d not in IGNORED_DIRS and not d.startswith(".")
            and not (Path(current) / d).is_symlink()
        ]

        dirs.sort()
        for name in sorted(names):
            path = Path(current) / name
            relative = path.relative_to(root)

            if path.is_symlink():
                continue

            if name.startswith(".env") or name in SECRET_NAMES or path.suffix.lower() in SECRET_SUFFIXES:
                secret_count += 1
                continue

            if len(files) >= 5000:
                truncated = True
                break

            files.append(relative.as_posix())

        if truncated:
            break

    return files, secret_count, truncated


def run_audit(project_path):
    project = Project.load(project_path)
    root = project.root

    files, secret_count, truncated = inspect_project(root)

    stack = []
    for technology, indicators in STACK_FILES.items():
        if any(Path(f).name in indicators for f in files):
            stack.append(technology)

    docs = [
        "01-Project/PROJECT.md", "03-Architecture/ARCHITECTURE.md",
        "01-Project/CONVENTIONS.md", "01-Project/SECURITY.md", "04-Decisions/DECISIONS.md"
    ]

    vault = project.vault
    vault_files = []
    for current, dirs, names in os.walk(vault, followlinks=False):
        dirs[:] = [d for d in dirs if not d.startswith(".") and not (Path(current) / d).is_symlink()]
        vault_files.extend(Path(current) / n for n in names if n.endswith(".md") and not (Path(current) / n).is_symlink())

    branch, git_status = git_info(root)

    test_indicators = [
        f for f in files
        if "test" in f.lower() or "spec" in f.lower()
    ]

    audit_dir = project.path(".orq/audits")
    audit_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().astimezone()
    audit_id = new_id("AUDIT")
    report = audit_dir / f"{audit_id}.md"

    tree = "\n".join(f"- `{f}`" for f in files[:200])
    if truncated:
        tree += "\n- ... inventário limitado a 5000 arquivos"

    missing_docs = [
        name for name in docs
        if not project.path(f"{project.config['context']['vault_path']}/{name}").is_file()
    ]

    content = f"""# Auditoria {audit_id}

- Data: {timestamp.isoformat()}
- Projeto: `{root}`
- Método: inspeção local determinística
- Envio externo: não realizado

## 1. Resumo

- Arquivos identificados: {len(files)}
- Tecnologias indicadas: {", ".join(stack) or "Não identificadas"}
- Indicadores de testes: {len(test_indicators)}
- Arquivos potencialmente sensíveis excluídos: {secret_count}
- Inventário truncado: {"sim" if truncated else "não"}

## 2. Estado do Git

- Branch: `{branch}`
- Alterações: `{git_status}`

## 3. Tecnologias identificadas

{chr(10).join("- " + item for item in stack) or "- Não identificadas"}

## 4. Documentação do projeto

Vault: `{vault}`

- Notas Markdown encontradas: {len(vault_files)}
- Documentos ausentes: {", ".join(missing_docs) if missing_docs else "Nenhum"}

## 5. Indicadores de testes

{chr(10).join("- `" + item + "`" for item in test_indicators[:50]) or "- Nenhum indicador encontrado"}

## 6. Inventário de arquivos

{tree or "- Nenhum arquivo encontrado"}

## 7. Pontos que exigem investigação

- Confirmar os requisitos funcionais do projeto.
- Validar a arquitetura e as tecnologias efetivamente utilizadas.
- Verificar se existem testes automatizados e como executá-los.
- Confirmar dependências e riscos de segurança.
- Identificar lacunas entre a documentação e o código.

## 8. Limitações

Esta auditoria identifica indicadores estruturais.
Ela não comprova que as tecnologias estão em uso,
não executa testes e não interpreta requisitos de negócio.
Os arquivos potencialmente sensíveis foram excluídos pelo nome,
mas isso não substitui um scanner de segredos.

## 9. Próxima etapa

Submeter este relatório e o contexto relevante ao planejador
para produzir um plano de tarefas sujeito à aprovação humana.
"""

    with report.open("x", encoding="utf-8") as handle:
        handle.write(content)
    return report
