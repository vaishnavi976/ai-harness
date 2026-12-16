"""Read-only MCP server for Craft Studio (myeteam.ai).

Only HTTP GET is ever sent. There is no tool that creates, edits or deletes.
Configuration comes from environment variables (see .env.example).
"""
from __future__ import annotations

import os
from typing import Any

import httpx
from mcp.server.mcpserver import MCPServer

BASE = os.environ.get("CRAFT_API_BASE", "https://www.myeteam.ai").rstrip("/")
TOKEN = os.environ.get("CRAFT_API_TOKEN", "")
AUTH_HEADER = os.environ.get("CRAFT_AUTH_HEADER", "Authorization")
AUTH_SCHEME = os.environ.get("CRAFT_AUTH_SCHEME", "Bearer")
TASKS_PATH = os.environ.get("CRAFT_TASKS_PATH", "")
REQS_PATH = os.environ.get("CRAFT_REQUIREMENTS_PATH", "")
PROJECT_ID = os.environ.get("CRAFT_PROJECT_ID", "")

mcp = MCPServer("craft-studio")


def _headers() -> dict[str, str]:
    value = f"{AUTH_SCHEME} {TOKEN}".strip() if AUTH_SCHEME else TOKEN
    return {AUTH_HEADER: value, "Accept": "application/json"}


def _get(path: str, params: dict[str, Any] | None = None) -> Any:
    if not TOKEN:
        return {"error": "CRAFT_API_TOKEN is not set in .env"}
    if not path:
        return {"error": "API path not configured. Set CRAFT_TASKS_PATH / CRAFT_REQUIREMENTS_PATH in .env"}
    path = path.replace("{project_id}", PROJECT_ID)
    url = path if path.startswith("http") else f"{BASE}/{path.lstrip('/')}"
    try:
        r = httpx.get(url, headers=_headers(), params=params or {}, timeout=30)
    except httpx.HTTPError as e:
        return {"error": f"request failed: {type(e).__name__}"}
    if r.status_code >= 400:
        return {"error": f"HTTP {r.status_code}", "body": r.text[:500]}
    try:
        return r.json()
    except ValueError:
        return {"error": "response was not JSON", "body": r.text[:500]}


@mcp.tool()
def craft_status() -> dict[str, Any]:
    """Check configuration (never returns the token)."""
    return {
        "base": BASE,
        "token_set": bool(TOKEN),
        "tasks_path_set": bool(TASKS_PATH),
        "requirements_path_set": bool(REQS_PATH),
        "project_id": PROJECT_ID,
    }


@mcp.tool()
def list_my_tasks(updated_since: str | None = None) -> Any:
    """List my tasks in Craft Studio. updated_since: ISO date-time, optional."""
    return _get(TASKS_PATH, {"updated_since": updated_since} if updated_since else None)


@mcp.tool()
def list_requirements(updated_since: str | None = None) -> Any:
    """List requirements added by product owners. updated_since: ISO date-time, optional."""
    return _get(REQS_PATH, {"updated_since": updated_since} if updated_since else None)


if __name__ == "__main__":
    mcp.run()
