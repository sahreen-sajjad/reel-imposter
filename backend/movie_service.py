import json
import sys

from pathlib import Path
from langchain_mcp_adapters.client import MultiServerMCPClient

ROOT = Path(__file__).resolve().parents[1]


async def fetch_random_movie() -> dict:

    client = MultiServerMCPClient({
        "movies": {
            "command": sys.executable,
            "args": [
                str(ROOT / "mcp_server" / "server.py")
            ],
            "transport": "stdio"
        }
    })

    tools = await client.get_tools()

    tool = next(
        t for t in tools
        if t.name == "get_random_movie"
    )

    result = await tool.ainvoke({})

    if isinstance(result, list):
        for item in result:
            if item.get("type") == "text":
                return json.loads(item["text"])

    if isinstance(result, dict):
        return result

    raise ValueError("Unexpected MCP response")