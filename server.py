from mcp.server.fastmcp import FastMCP
from datetime import datetime

# 1. Create your MCP server and give it a name
mcp = FastMCP("time-server")

# 2. Define a tool — this is what Claude (or any AI) can call
@mcp.tool()
def get_current_time() -> str:
    """Returns the current date and time."""
    now = datetime.now()
    return now.strftime("Date: %Y-%m-%d | Time: %H:%M:%S")

# 3. Run the server
if __name__ == "__main__":
    mcp.run(transport="stdio")