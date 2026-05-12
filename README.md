# shellserver

Simple MCP server in Python that exposes one tool and one resource.

## Setup

```bash
uv sync
```

## Run

```bash
uv run server.py
```

## Tool

- `terminal_tool(command: str, timeout_seconds: int = 30)`
  - Runs the shell command on the server machine.
  - Returns `ok`, `exit_code`, `stdout`, and `stderr`.

## Resource

- `docs://mcpServer`
  - Reads and returns the contents of `resource/mcpServer.md`.
