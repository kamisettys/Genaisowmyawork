from mcp.server.fastmcp import FastMCP,Context
from fastapi import FastAPI
import time

mcp=FastMCP(name="FastMCP API Demo")
api=FastAPI()

@api.get("/")
def read_root():
    return {"message": "Welcome to the FastMCP API Demo!"}

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b    

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together."""
    return a * b

@mcp.tool()
def dummy_long_lived_task(a:int, b: int, ctx:Context):
    ctx.info("Starting long lived task")
    ctx.report_progress(0.1)
    time.sleep(5)
    ctx.report_progress(0.5)
    time.sleep(5)
    ctx.report_progress(0.9)
    ctx.info("Finished long lived task")
    return a + b


#api.mount("/mcp", mcp.http_app())

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
