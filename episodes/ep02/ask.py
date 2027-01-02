import asyncio
import sys

from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server = StdioServerParameters(command=sys.executable, args=["server.py"])
    async with Client(stdio_client(server)) as client:
        result = await client.call_tool("order_status", {"number": 1042})
        print(result.content[0].text)

asyncio.run(main())
