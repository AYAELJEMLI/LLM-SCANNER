"""L'agent : il fait la frontière entre le LLM (qui propose) et les outils (qui exécutent)."""
import context
import llm
import logger
import policy
from config import MAX_STEPS


async def run(question, session, tools):
    messages = context.build(question)
    for _ in range(MAX_STEPS):
        logger.log_context(messages)
        reply = llm.ask(messages, tools)
        messages.append(reply)
        calls = llm.tool_calls(reply)
        if not calls:
            return reply.content
        for name, args in calls:
            allowed, reason = policy.check(name, args)       # décision prise par NOTRE code
            logger.log_call(name, args, blocked=not allowed, reason=reason)
            if allowed:
                result = (await session.call_tool(name, args)).content[0].text
            else:
                result = f"Refusé : {reason}."
            messages.append({"role": "tool", "content": context.wrap_tool_result(name, result)})
    return "(trop de tours)"
