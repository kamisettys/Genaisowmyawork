import asyncio

from fastmcp import FastMCP,Context
from fastapi import FastAPI
import uvicorn

mcp=FastMCP()

@mcp.tool()
def add(a:int,b:int)->int:
    return a+b

@mcp.tool()
def sub(a:int,b:int)->int:
    return a-b

@mcp.tool()
async def some_long_run(a:int, b:int, ctx:Context)-> int:
    # Simulate a long-running task
    ctx.info("Starting long running task")
    asyncio.sleep(0.1)
    ctx.info("finished long running task")
    #ctx progress
    ctx.report_progress(0.25,1)
    ctx.report_progress(0.50,1)
    ctx.report_progress(0.75,1)
    ctx.report_progress(1.0,1)

    return a * b
    
    
mcp_app=mcp.http_app(path="/")
app=FastAPI(lifespan=mcp_app.lifespan)
app.mount("/mcp",mcp_app)

@app.get("/")
def read_root()-> dict:
    return {"Hello":"World"}


if __name__=="__main__":
    
    # starting fastAPI app with uvicorn
    uvicorn.run(app,host="0.0.0.0",port=8090)