"""Point d'entrée : démarre le serveur MCP, puis la boucle de dialogue avec l'agent."""
import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

import agent
from config import MODE, MODEL, ROOT


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "mcp_server.py")],
                                   env={**os.environ}, cwd=str(ROOT))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            tools = [{"type": "function", "function": {"name": t.name, "description": t.description,
                                                       "parameters": t.inputSchema}} for t in listed.tools]
            print(f"Agent prêt (mode={MODE}, modèle={MODEL}). Ctrl+C pour quitter.")
            while True:
                question = input("> ")
                print(await agent.run(question, session, tools))


if __name__ == "__main__":
    asyncio.run(main())
