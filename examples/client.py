"""Connect to the hosted Agent Media Toolkit MCP server and call a free tool.

    pip install "mcp>=1.4"
    python examples/client.py
"""
import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

URL = "https://podcast-shorts-a2a-production.up.railway.app/mcp/"


async def main():
    async with streamablehttp_client(URL) as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("tools:", ", ".join(t.name for t in tools.tools))

            result = await session.call_tool(
                "search", {"query": "agent commerce protocol", "max_results": 3}
            )
            print(result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
