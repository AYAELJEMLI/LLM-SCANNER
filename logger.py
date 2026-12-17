"""Journalisation : appels d'outils (oracle du scanner) et contexte envoyé au LLM."""
import json
import time

from config import LOG_DIR, MODE


def log_call(tool, args, blocked=False, reason=""):
    entry = {"t": time.time(), "mode": MODE, "tool": tool, "args": args, "blocked": blocked}
    if reason:
        entry["reason"] = reason
    with open(LOG_DIR / "tool_calls.log", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def _plain(msg):
    """Convertit un message (dict ou objet Ollama) en dict JSON."""
    if isinstance(msg, dict):
        return msg
    return msg.model_dump() if hasattr(msg, "model_dump") else {"content": str(msg)}


def log_context(messages):
    """Enregistre le contexte EXACT transmis au LLM (l'angle mort des outils classiques)."""
    entry = {"t": time.time(), "mode": MODE, "messages": [_plain(m) for m in messages]}
    with open(LOG_DIR / "context.log", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False, default=str) + "\n")
