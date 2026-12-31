"""
File: test_server.py
Author: AI Assistant
Created: 2026-12-31
Purpose: Proves the server shown in the wide sample works, over the real stdio transport.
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
        for item, expected in {"mug": "12", "lamp": "0"}.items():
            result = await client.call_tool("stock_level", {"item": item})
            assert result.content[0].text == expected, result
    print("PASS: known item and unknown item both correct")


asyncio.run(main())
