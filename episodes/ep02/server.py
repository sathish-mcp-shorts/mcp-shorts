from mcp.server import MCPServer

mcp = MCPServer("orders")
ORDERS = {1042: "Shipped", 1043: "Packing"}

@mcp.tool()
def order_status(number: int) -> str:
    """Get the status of an order."""
    return ORDERS.get(number, "Unknown")

mcp.run()
