"""Serveur MCP : expose les outils. Il EXÉCUTE, il ne décide pas (la décision est dans policy.py)."""
from mcp.server.fastmcp import FastMCP

from tools import ALL_TOOLS

mcp = FastMCP("fictivecorp-assistant")
for fn in ALL_TOOLS:
    mcp.tool()(fn)

if __name__ == "__main__":
    mcp.run()
