from mcp.server.fastmcp import FastMCP
from s
from fastapi import FastAPI

# for rest api
app =FastAPI()

# for MCP
mcp= FastMCP("sse-demo")

@mcp.tool()
def add(a:int, b:int):
    """
    Adds two numbers

    Args:
        a (int): _description_
        b (int): _description_
    """
    return a+b

@mcp.tool()
def echo(message:str):
    """
    Echoes a message

    Args:
        message (str): _description_
    """
    return  f"you said: {message}"

@app.get("/")
def read_root():
    return {"Hello": "World"}

# #lifecycle manager
# @asynccontextmanager
# async def combined_lifespan(app:FastAPI):
#     #run both life spans
#     async with app.lifespan(app):
#         async with mcp_app.lifespan(app):
#             yield

#mount mcp app to fastapi app
mcp_app = mcp.streamable_http_app()
app.mount("/mcp", mcp_app)



# if __name__ == "__main__":
#     mcp.run(transport="streamable-http")
