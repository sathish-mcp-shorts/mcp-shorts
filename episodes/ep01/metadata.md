# Episode 1: YouTube upload details

**Title**
What is MCP? Claude's "USB port" explained in 50 seconds #Shorts

**Description**
Claude can't reach your database or internal tools on its own. MCP (Model Context Protocol) is the open standard that connects them. Here's how it works, with a complete MCP server in a few lines of Python.

Code from this video (Python MCP SDK v2, install with: pip install "mcp>=2"):

    from mcp.server import MCPServer

    mcp = MCPServer("orders")
    ORDERS = {1042: "Shipped"}

    @mcp.tool()
    def order_status(order_id: int) -> str:
        """Get the status of an order."""
        return ORDERS.get(order_id, "Not found")

    mcp.run()

Next episode: build and run this server from scratch.
Official docs: https://modelcontextprotocol.io

Independent educational content, not affiliated with Anthropic. Narration uses an AI voice.

#MCP #Claude #ModelContextProtocol #Python #AI

**Tags**
mcp, model context protocol, claude, claude mcp, mcp server, python, ai tools, ai agents, mcp tutorial

**Settings**: Not made for kids. Category: Education or Science & Technology.
**Pinned comment**: What should Claude connect to in your setup? Database, files, or an API?
