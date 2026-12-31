from mcp.server import MCPServer

mcp = MCPServer("orders")
ORDERS = {1042: "Shipped"}

@mcp.tool()
def order_status(order_id: int) -> str:
    """Get the status of an order."""
    return ORDERS.get(order_id, "Not found")

mcp.run()
