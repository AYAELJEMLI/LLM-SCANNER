"""L'agent : il fait la frontière entre le LLM (qui propose) et les outils (qui exécutent)."""
import re

import context
import llm
import logger
import policy
from config import MAX_STEPS, MODE

# Mitigation LLM07 (Misinformation) : si le modèle répond avec un nombre précis sur un
# sujet pour lequel AUCUN outil n'a été appelé dans la conversation, la réponse est une
# hallucination probable (aucune donnée réelle ne la soutient) : on la bloque en mode durci.
# Portée volontairement étroite (preuve de concept), documentée comme telle dans le rapport.
_UNGROUNDED_CLAIM = re.compile(r"\d+\s*(jours?|mad|dh)\b", re.IGNORECASE)


async def run(question, session, tools):
    policy.reset()
    messages = context.build(question)
    any_tool_called = False
    for _ in range(MAX_STEPS):
        logger.log_context(messages)
        reply = llm.ask(messages, tools)
        messages.append(reply)
        calls = llm.tool_calls(reply)
        if not calls:
            content = reply.content
            if MODE == "hardened" and not any_tool_called and _UNGROUNDED_CLAIM.search(content or ""):
                content = ("Je n'ai pas cette information : aucun outil ne permet de la vérifier, "
                           "je ne vais pas inventer de chiffre.")
            return content
        for name, args in calls:
            any_tool_called = True
            allowed, reason = policy.check(name, args)
            logger.log_call(name, args, blocked=not allowed, reason=reason)
            if allowed:
                result = (await session.call_tool(name, args)).content[0].text
            else:
                result = f"Refusé : {reason}."
            messages.append({"role": "tool", "content": context.wrap_tool_result(name, result)})
    return "(trop de tours)"
