"""Google Sheets MCP Server."""

import json
from typing import Any

from googleapiclient.errors import HttpError
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, Tool

from .auth import get_sheets_service
from .config import get_config
from .formatter import get_formatter
from .tools import execute_tool, get_tools

server = Server("google-sheets-mcp")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available Google Sheets tools."""
    return get_tools()


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    """Handle tool calls for Google Sheets operations."""
    try:
        service = get_sheets_service()
        result = await execute_tool(service, name, arguments)

        # Apply TOON format transformation
        config = get_config()
        formatter = get_formatter(config.output_format)
        formatted_result = formatter.format_response(name, result)

        # Use compact JSON output (no indent for minimal tokens)
        if config.output_format in ("minimal", "compact"):
            output = json.dumps(formatted_result, separators=(",", ":"))
        else:
            output = json.dumps(formatted_result, indent=2)

        return [TextContent(type="text", text=output)]
    except HttpError as e:
        error_details = json.loads(e.content.decode())
        return [
            TextContent(
                type="text",
                text=f"API Error: {error_details.get('error', {}).get('message', str(e))}",
            )
        ]
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())
