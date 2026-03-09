"""MCP server entrypoint for the Client Tracker toolset."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ClientTracker", host="0.0.0.0", port=8000)

# Import controllers after creating the MCP instance so that tools register automatically.
from .controllers import client  
from .controllers import product 
from .controllers import transaction 


def main() -> None:
    """
    Run the Client Tracker MCP server.
    This MCP Server is a wrapper for the Client Tracker API, allowing tools to interact with the API via MCP tools.
    It provides an interface for retrieving and updating client, product, and transaction data through defined tools that make HTTP requests to the underlying API.
    """

    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
