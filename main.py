"""Entry point for Google Sheets MCP Server."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from google_sheets_mcp import main

if __name__ == "__main__":
    asyncio.run(main())
