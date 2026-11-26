import asyncio
import sys

from pathlib import Path
from langchain_mcp_adapters.client import MultiServerMCPClient

ROOT = Path(__file__).resolve().parents[1]


async def main():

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

    print("Available MCP tools:")

    for tool in tools:
        print("-", tool.name)

    random_movie_tool = next(
        tool for tool in tools
        if tool.name == "get_random_movie"
    )

    result = await random_movie_tool.ainvoke({})

    print("\nRandom movie:")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())