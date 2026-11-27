"""Configuração validada e caminhos restritos à raiz do projeto."""
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4
import json
import tomllib


class ProjectError(ValueError):
    """Erro de entrada que pode ser apresentado diretamente na CLI."""


def new_id(prefix: str) -> str:
    return f"{prefix}-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}-{uuid4().hex[:8]}"


def local_path(root: Path, relative: str) -> Path:
    """Rejeita caminhos absolutos, travessia e links simbólicos intermediários."""
    if not isinstance(relative, str) or not relative.strip():
        raise ProjectError("Caminho local precisa ser um texto não vazio.")
    part = Path(relative)
    if part.is_absolute() or ".." in part.parts or part == Path("."):
        raise ProjectError(f"Caminho precisa ser relativo ao projeto: {relative}")
    candidate = root
    for component in part.parts:
        candidate = candidate / component
        if candidate.is_symlink():
            raise ProjectError(f"Link simbólico não permitido: {relative}")
    return candidate


def validate_config(root: Path, config: dict) -> dict:
    required = {
        "project": {"name": str, "context_version": int},
        "privacy": {"profile": str, "send_entire_repository": bool,
                    "exclude_secrets": bool, "store_full_agent_transcripts": bool},
        "autonomy": {"mode": str, "require_plan_approval": bool,
                     "allow_approved_tasks_to_run": bool, "allow_agent_merge": bool,
                     "allow_agent_push": bool},
        "execution": {"parallel_tasks": bool, "isolate_worktrees": bool,
                      "require_task_file_scope": bool},
    }
    for section, fields in required.items():
        if not isinstance(config.get(section), dict):
            raise ProjectError(f"Seção obrigatória ausente ou inválida: [{section}]")
        for field, kind in fields.items():
            value = config[section].get(field)
            if type(value) is not kind or (kind is str and not value.strip()):
                raise ProjectError(f"Configuração inválida: {section}.{field}")
    if config["project"]["context_version"] != 1:
        raise ProjectError("Versão de contexto não suportada; esperado: 1.")
    if config["privacy"]["profile"] != "consumer":
        raise ProjectError("Esta versão suporta apenas privacy.profile = consumer.")
    if config["autonomy"]["mode"] != "approved_plan":
        raise ProjectError("Esta versão suporta apenas autonomy.mode = approved_plan.")
    context = config.setdefault("context", {})
    if not isinstance(context, dict):
        raise ProjectError("Seção [context] inválida.")
    context.setdefault("vault_path", "knowledge")
    context.setdefault("index_file", "00-Home/ORQ-Home.md")
    vault = local_path(root, context["vault_path"])
    local_path(vault, context["index_file"])
    if Path(context["vault_path"]).parts[0] in {".orq", ".git", ".venv"}:
        raise ProjectError("O Vault não pode usar diretórios de controle ou ambiente virtual.")
    for key, default, maximum in (("max_notes", 30, 100), ("max_chars", 40000, 200000),
                                  ("max_file_chars", 12000, 50000)):
        value = context.get(key, default)
        if type(value) is not int or not 1 <= value <= maximum:
            raise ProjectError(f"context.{key} precisa ser inteiro entre 1 e {maximum}.")
    excludes = context.get("exclude", [])
    if not isinstance(excludes, list) or any(not isinstance(item, str) or not item.strip() for item in excludes):
        raise ProjectError("context.exclude precisa ser uma lista de padrões de texto.")
    return config


@dataclass(frozen=True)
class Project:
    root: Path
    config: dict

    @classmethod
    def load(cls, path: str | Path) -> "Project":
        root = Path(path).expanduser().resolve()
        config_path = local_path(root, ".orq/config.toml")
        if not config_path.is_file():
            raise ProjectError("Projeto não inicializado. Execute orq init.")
        try:
            config = tomllib.loads(config_path.read_text(encoding="utf-8"))
        except (tomllib.TOMLDecodeError, UnicodeError) as error:
            raise ProjectError("config.toml inválido; revise a sintaxe TOML e a codificação UTF-8.") from error
        return cls(root, validate_config(root, config))

    def path(self, relative: str) -> Path:
        return local_path(self.root, relative)

    @property
    def vault(self) -> Path:
        return self.path(self.config["context"]["vault_path"])

    @classmethod
    def initialize(cls, path: str | Path) -> "Project":
        root = Path(path).expanduser().resolve()
        if root.exists() and not root.is_dir():
            raise ProjectError("A raiz do projeto precisa ser um diretório.")
        config_path = local_path(root, ".orq/config.toml")
        if config_path.exists():
            project = cls.load(root)
        else:
            config = {
                "project": {"name": root.name, "context_version": 1},
                "privacy": {"profile": "consumer", "send_entire_repository": False,
                            "exclude_secrets": True, "store_full_agent_transcripts": False},
                "autonomy": {"mode": "approved_plan", "require_plan_approval": True,
                             "allow_approved_tasks_to_run": True, "allow_agent_merge": False,
                             "allow_agent_push": False},
                "execution": {"parallel_tasks": False, "isolate_worktrees": True,
                              "require_task_file_scope": True},
                "context": {"vault_path": "knowledge", "index_file": "00-Home/ORQ-Home.md"},
            }
            project = cls(root, validate_config(root, config))
        documents = {
            "01-Project/PROJECT.md": "# Projeto\n\n## Objetivo\n\n## Escopo\n\n## Estado atual\n",
            "01-Project/CONVENTIONS.md": "# Convenções\n\n## Código\n\n## Testes\n\n## Git\n",
            "01-Project/SECURITY.md": "# Segurança\n\nNão incluir credenciais ou dados pessoais desnecessários nas notas.\nO perfil consumer não garante retenção zero nos provedores.\n",
            "02-Requirements/REQUIREMENTS.md": "# Requisitos\n\n## Funcionais\n\n## Não funcionais\n\n## Critérios de aceitação\n",
            "03-Architecture/ARCHITECTURE.md": "# Arquitetura\n\n## Componentes\n\n## Fluxos\n\n## Tecnologias\n",
            "04-Decisions/DECISIONS.md": "# Decisões\n\nRegistrar contexto, decisão, alternativas e consequências.\n",
            "05-Research/RESEARCH.md": "# Pesquisas\n\nRegistrar pergunta, fonte, evidência e conclusão.\n",
            "06-Operations/OPERATIONS.md": "# Operação\n\n## Executar\n\n## Testar\n\n## Diagnosticar\n",
            "07-Logs/CHANGELOG.md": "# Histórico\n\nRegistrar mudanças relevantes.\n",
        }
        index = project.config["context"]["index_file"]
        if index in documents:
            raise ProjectError("O índice precisa ter um caminho diferente dos documentos do Vault.")
        documents[index] = "# Central de conhecimento\n\n" + "\n".join(
            f"- [[{name.removesuffix('.md')}]]" for name in documents
        ) + "\n"
        paths = [(local_path(project.vault, name), text) for name, text in documents.items()]
        folders = [project.path(f".orq/{name}") for name in
                   ("context", "audits", "plans", "tasks", "reports", "history")]
        # Valida todos os destinos conhecidos antes de escrever.
        for target in folders + [project.vault]:
            if target.exists() and not target.is_dir():
                raise ProjectError(f"Diretório esperado: {target}")
        for target, _ in paths:
            for parent in target.parents:
                if parent == root:
                    break
                if parent.exists() and not parent.is_dir():
                    raise ProjectError(f"Diretório esperado: {parent}")
            if target.exists() and not target.is_file():
                raise ProjectError(f"Arquivo esperado: {target}")
        for folder in folders:
            folder.mkdir(parents=True, exist_ok=True)
        if not config_path.exists():
            lines = []
            for section, values in project.config.items():
                lines.append(f"[{section}]")
                for key, value in values.items():
                    lines.append(f"{key} = {json.dumps(value, ensure_ascii=False)}")
                lines.append("")
            with config_path.open("x", encoding="utf-8") as handle:
                handle.write("\n".join(lines))
        for target, text in paths:
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                with target.open("x", encoding="utf-8") as handle:
                    handle.write(text)
        return project
