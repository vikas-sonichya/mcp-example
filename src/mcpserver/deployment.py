from mcp.server.fastmcp import FastMCP

mcp=FastMCP("demo")

@mcp.tool()
def add(a: float, b: float  ) -> float:
    """
    add two numbers
    """
    return a + b



