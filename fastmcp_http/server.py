from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Streamable demo")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def echo(message: str) -> str:
    """Echo the input message."""
    return f"you said: {message}"

if __name__=="__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
