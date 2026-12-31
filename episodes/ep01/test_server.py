"""
File: test_server.py
Author: AI Assistant
Created: 2026-12-30
Purpose: Proves the server shown on screen works, over the real stdio transport.
Run: python test_server.py
"""
import asyncio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).with_name("server.py")


async def main() -> None:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
    async with Client(stdio_client(params)) as client:
        tools = (await client.list_tools()).tools
        assert [t.name for t in tools] == ["order_status"], tools

        found = await client.call_tool("order_status", {"order_id": 1042})
        assert found.content[0].text == "Shipped", found

        missing = await client.call_tool("order_status", {"order_id": 1})
        assert missing.content[0].text == "Not found", missing
    print("PASS: 1 tool listed, known order and unknown order both correct")


asyncio.run(main())
