"""Transições de domínio; a autorização persistente virá na governança."""
from .project import ProjectError

PLAN_TRANSITIONS = {
    "draft": {"awaiting_validation", "cancelled"},
    "awaiting_validation": {"invalid", "awaiting_approval", "cancelled"},
    "invalid": {"draft", "cancelled"},
    "awaiting_approval": {"approved", "rejected", "draft", "cancelled"},
    "approved": {"in_progress", "draft", "cancelled"},
    "in_progress": {"completed", "cancelled"},
    "completed": set(), "rejected": {"draft", "cancelled"}, "cancelled": set(),
}
TASK_TRANSITIONS = {
    "pending": {"blocked", "ready", "cancelled"},
    "blocked": {"ready", "cancelled"},
    "ready": {"dispatched", "blocked", "cancelled"},
    "dispatched": {"running", "failed", "cancelled"},
    "running": {"review_pending", "failed", "cancelled"},
    "review_pending": {"passed", "failed", "cancelled"},
    "failed": {"ready", "cancelled"}, "passed": set(), "cancelled": set(),
}


def transition(kind: str, current: str, target: str) -> str:
    """Valida uma transição; não aprova nem persiste planos."""
    tables = {"plan": PLAN_TRANSITIONS, "task": TASK_TRANSITIONS}
    if kind not in tables or target not in tables[kind].get(current, set()):
        raise ProjectError(f"Transição inválida: {kind} {current} -> {target}")
    return target
