"""Interface de terminal; regras de projeto residem no Core."""
import argparse
import json
import platform
import shutil
import sys
from pathlib import Path

from orq import __version__
from orq.audit import run_audit
from orq.context import collect_context
from orq.planner import create_plan
from orq.core import Project, ProjectError, new_id


def emit(args: argparse.Namespace, data: dict, message: str) -> None:
    if getattr(args, "json", False):
        print(json.dumps(data, ensure_ascii=False))
    else:
        print(message)


def command_doctor(_args: argparse.Namespace) -> int:
    for name, value in {
        "Sistema": platform.platform(), "Python": platform.python_version(),
        "Git": shutil.which("git"), "Claude Code": shutil.which("claude"),
        "Codex CLI": shutil.which("codex"), "Antigravity CLI": shutil.which("agy"),
    }.items():
        print(f"{name:18} {value or 'Não encontrado'}")
    print("[INFO] Presença das CLIs não confirma autenticação ou capacidades.")
    print("[INFO] Agentes externos não são necessários para o fluxo local desta versão.")
    return 0 if sys.version_info >= (3, 11) and shutil.which("git") else 1


def command_init(args: argparse.Namespace) -> int:
    project = Project.initialize(args.path)
    emit(args, {"project": str(project.root), "vault": str(project.vault)},
         f"[OK] Projeto inicializado: {project.root}\n[OK] Vault local: {project.vault}")
    return 0


def command_status(args: argparse.Namespace) -> int:
    project = Project.load(args.path)
    counts = {}
    latest = {}
    for section in ("audits", "context", "plans", "tasks", "reports"):
        folder = project.path(f".orq/{section}")
        items = sorted(p for p in folder.iterdir() if not p.is_symlink()) if folder.is_dir() else []
        counts[section] = len(items)
        latest[section] = str(items[-1]) if items else None
    data = {"project": str(project.root), "privacy": project.config['privacy']['profile'],
            "autonomy": project.config['autonomy']['mode'], "vault": str(project.vault),
            "counts": counts, "latest": latest, "agent_execution": False}
    text = (f"Projeto: {project.root}\nPrivacidade: {data['privacy']}\n"
            f"Autonomia: {data['autonomy']}\nVault: {project.vault}\n")
    text += "\n".join(f"{name:12} {count}" for name, count in counts.items())
    text += f"\nÚltimo pacote: {latest['plans'] or 'nenhum'}"
    text += "\n[INFO] Execução de agentes e aprovações ainda não implementadas."
    emit(args, data, text)
    return 0


def command_audit(args: argparse.Namespace) -> int:
    report = run_audit(args.path)
    emit(args, {"report": str(report)}, f"[OK] Auditoria local: {report}")
    return 0


def command_context(args: argparse.Namespace) -> int:
    project = Project.load(args.path)
    bundle = collect_context(project, args.query)
    folder = project.path(".orq/context")
    folder.mkdir(parents=True, exist_ok=True)
    report = folder / f"{new_id('CONTEXT')}.md"
    with report.open('x', encoding='utf-8') as handle:
        handle.write(bundle.markdown())
    emit(args, {"report": str(report), "notes": len(bundle.documents), "characters": len(bundle.text)},
         f"[OK] Contexto local: {report}\n[INFO] Revise o manifesto antes de compartilhar.")
    return 0


def command_plan(args: argparse.Namespace) -> int:
    request = " ".join(args.request)
    if args.request_file:
        if request:
            raise ProjectError("Use um pedido em texto ou --request-file, não ambos.")
        source = Path(args.request_file).expanduser()
        if not source.is_file():
            raise ProjectError("O pedido precisa ser um arquivo regular.")
        if source.stat().st_size > 100000:
            raise ProjectError("O arquivo do pedido precisa ter no máximo 100000 bytes.")
        try:
            request = source.read_text(encoding='utf-8')
        except UnicodeError as error:
            raise ProjectError("O arquivo do pedido precisa estar em UTF-8.") from error
    folder = create_plan(args.path, request)
    emit(args, {"plan_dir": str(folder), "plan_id": folder.name, "status": "draft"},
         f"[OK] Pacote de planejamento: {folder}\n"
         "[INFO] Pacote em rascunho; nenhuma IA acionada ou tarefa executada.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="orq", description="Auditoria e contexto local para desenvolvimento com IA")
    parser.add_argument("--version", action="version", version=f"ORQ {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text, handler in (
        ("doctor", "Diagnosticar ambiente", command_doctor),
        ("init", "Inicializar projeto e Vault local", command_init),
        ("status", "Consultar projeto e último pacote", command_status),
        ("audit", "Auditar estrutura local", command_audit),
        ("context", "Selecionar notas locais por assunto", command_context),
        ("plan", "Preparar pacote local para planejamento", command_plan),
    ):
        command = commands.add_parser(name, help=help_text)
        if name == "plan":
            command.add_argument("request", nargs="*")
            command.add_argument("--request-file", help="Pedido em arquivo UTF-8")
            command.add_argument("--path", default=".")
        elif name == "context":
            command.add_argument("--path", default=".")
            command.add_argument("--query", default="", help="Assunto para priorizar notas")
        elif name != "doctor":
            command.add_argument("path", nargs="?", default=".")
        if name != "doctor":
            command.add_argument("--json", action="store_true", help="Resultado legível por scripts")
        command.set_defaults(func=handler)
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ValueError, OSError) as error:
        print(f"[ERRO] {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("[INTERROMPIDO] Operação cancelada.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
