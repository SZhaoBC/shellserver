import asyncio
import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from mcp import StdioServerParameters

load_dotenv()
print(os.getenv("OPENAI_API_KEY"))

llm = ChatOpenAI()

stdio_server_parameters = StdioServerParameters(
    command="python",
    args=["server/weather_server.py"],
)

async def main():
    print("Starting server...")

if __name__ == "__main__":
    asyncio.run(main())

# from __future__ import annotations

# import subprocess
# from pathlib import Path
# from typing import Any

# from mcp.server.fastmcp import FastMCP

# mcp = FastMCP("shellserver")
# RESOURCE_DIR = Path(__file__).resolve().parent / "resource"
# MCP_SERVER_MARKDOWN_PATH = RESOURCE_DIR / "mcpServer.md"


# @mcp.tool()
# def terminal_tool(command: str, timeout_seconds: int = 30) -> dict[str, Any]:
#     """Run a terminal command and return stdout/stderr."""
#     if not command.strip():
#         return {
#             "ok": False,
#             "error": "Command cannot be empty.",
#             "command": command,
#         }

#     if timeout_seconds <= 0:
#         return {
#             "ok": False,
#             "error": "timeout_seconds must be greater than 0.",
#             "command": command,
#         }

#     try:
#         completed = subprocess.run(
#             command,
#             shell=True,
#             check=False,
#             capture_output=True,
#             text=True,
#             timeout=timeout_seconds,
#         )
#         return {
#             "ok": completed.returncode == 0,
#             "command": command,
#             "exit_code": completed.returncode,
#             "stdout": completed.stdout,
#             "stderr": completed.stderr,
#         }
#     except subprocess.TimeoutExpired as error:
#         return {
#             "ok": False,
#             "command": command,
#             "error": f"Command timed out after {timeout_seconds} seconds.",
#             "stdout": error.stdout or "",
#             "stderr": error.stderr or "",
#         }
#     except Exception as error:  # noqa: BLE001
#         return {
#             "ok": False,
#             "command": command,
#             "error": f"Unexpected error: {error}",
#         }


# @mcp.resource("docs://mcpServer")
# def get_mcp_server_markdown() -> str:
#     """Return MCP server notes from resource/mcpServer.md."""
#     return MCP_SERVER_MARKDOWN_PATH.read_text(encoding="utf-8")


# if __name__ == "__main__":
#     mcp.run()
