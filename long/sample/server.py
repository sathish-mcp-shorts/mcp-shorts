from mcp.server import MCPServer

mcp = MCPServer("shop")
STOCK = {"mug": 12}

@mcp.tool()
def stock_level(item: str) -> int:
    """Count how many of an item are left."""
    return STOCK.get(item, 0)

mcp.run()
