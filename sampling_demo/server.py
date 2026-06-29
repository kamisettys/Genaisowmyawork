from mcp.server.fastmcp import FastMCP,Context
from mcp.types import SamplingMessage, TextContent

mcp= FastMCP("Sampling Demo Server")

@mcp.tool()
async def explain(ctx:Context, topic: str)->str:
    """Ask MCP client to generate an explanation of a topic via MCP sampling."""
    prompt=f"Please explain the following topic in simple terms: {topic}"

    # this is key line:server -> client
    result=await ctx.session.create_message(
        messages=[
            SamplingMessage(
                content=TextContent(
                    type="text",
                    text=prompt
                ),
                role="user"

                )
        ],
        system_prompt="you are a helpful assistant ",
        max_tokens=400

    ) 
    return result.content.text

if __name__=="__main__":
    mcp.run(transport="stdio")


