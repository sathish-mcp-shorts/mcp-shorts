"""
File: test_server.py
Author: AI Assistant
Created: 2027-01-02
Purpose: Proves the server and the ask.py client shown on screen really work.
Run: python test_server.py
"""
import asyncio
import subprocess
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).parent


async def check_server() -> None:
    params = StdioServerParameters(command=sys.executable, args=[str(HERE / "server.py")])
    async with Client(stdio_client(params)) as client:
        tools = (await client.list_tools()).tools
        assert [t.name for t in tools] == ["order_status"], tools
        # The video says the docstring is the description that Claude reads.
        assert tools[0].description == "Get the status of an order.", tools[0]
        for number, expected in [(1042, "Shipped"), (1043, "Packing"), (1, "Unknown")]:
            result = await client.call_tool("order_status", {"number": number})
            assert result.content[0].text == expected, (number, result)


def check_client() -> None:
    run = subprocess.run([sys.executable, "ask.py"], cwd=HERE, capture_output=True, text=True, timeout=60)
    assert run.returncode == 0 and run.stdout.strip() == "Shipped", run


asyncio.run(check_server())
check_client()
print("PASS: tool, description, three lookups and ask.py are all correct")
