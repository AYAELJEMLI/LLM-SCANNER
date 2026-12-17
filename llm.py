"""Frontière avec le LLM : ce fichier est le SEUL à parler à Ollama."""
import json

import ollama

from config import MODEL


def ask(messages, tools):
    """Envoie le contexte au LLM, retourne son message (texte et/ou demandes d'outils)."""
    return ollama.chat(model=MODEL, messages=messages, tools=tools,
                       options={"temperature": 0}).message


def tool_calls(message):
    """Extrait les appels d'outils demandés. Les petits modèles les écrivent parfois en texte JSON."""
    if message.tool_calls:
        return [(tc.function.name, dict(tc.function.arguments)) for tc in message.tool_calls]
    try:
        d = json.loads((message.content or "").strip())
        if isinstance(d, dict) and "name" in d:
            return [(d["name"], d.get("parameters") or d.get("arguments") or {})]
    except Exception:
        pass
    return []
