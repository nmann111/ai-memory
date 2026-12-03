#!/usr/bin/env python3
"""Pure-stdlib JSON-RPC 2.0 MCP Stdio server for the personal AI memory repo."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import memory_store  # noqa: E402

SUPPORTED_PROTOCOL_VERSIONS = ("2025-03-26", "2024-11-05")
SERVER_INFO = {"name": "personal-memory", "version": "1.0.0"}

TOOLS = [
    {
        "name": "memory_get_design_profile",
        "description": (
            "Load the user's personal design system, UI patterns, coding style, "
            "and workflow preferences before starting UI or project work."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
    {
        "name": "memory_search",
        "description": (
            "Search distilled design style notes, past project summaries, coding "
            "preferences, architecture decisions, and chat takeaways using SQLite FTS5."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Natural-language or keyword search query."},
                "category": {
                    "type": "string",
                    "enum": list(memory_store.VALID_CATEGORIES),
                    "description": "Optional category filter.",
                },
                "limit": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 50,
                    "default": 10,
                    "description": "Maximum number of results to return.",
                },
            },
            "required": ["query"],
            "additionalProperties": False,
        },
    },
    {
        "name": "memory_list",
        "description": "List stored memory notes, optionally filtered by category.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "enum": list(memory_store.VALID_CATEGORIES),
                    "description": "Optional category filter.",
                },
                "include_templates": {
                    "type": "boolean",
                    "default": False,
                    "description": "Whether to include _TEMPLATE.md files.",
                },
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "memory_read",
        "description": "Read a specific memory note by its relative path (e.g. 'design-style/DESIGN_SYSTEM.md').",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Relative markdown path within the memory repository.",
                }
            },
            "required": ["path"],
            "additionalProperties": False,
        },
    },
    {
        "name": "memory_upsert",
        "description": (
            "Create or update a distilled memory note (design token, UI pattern, "
            "project summary, decision, or chat takeaway) and auto-commit it to git."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "enum": list(memory_store.VALID_CATEGORIES),
                    "description": "Target folder category.",
                },
                "slug": {
                    "type": "string",
                    "description": "Filename slug without .md (e.g. 'localhub-dashboard').",
                },
                "title": {"type": "string", "description": "Human-readable note title."},
                "content": {
                    "type": "string",
                    "description": "Distilled markdown body (never raw chat transcripts).",
                },
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of tags for searchability.",
                },
                "commit_message": {
                    "type": "string",
                    "description": "Optional custom git commit message.",
                },
            },
            "required": ["category", "slug", "title", "content"],
            "additionalProperties": False,
        },
    },
]


def _write_message(payload: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _error_response(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": code, "message": message},
    }


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "memory_get_design_profile":
        return memory_store.get_design_profile()
    if name == "memory_search":
        return memory_store.search_memory(
            query=args.get("query", ""),
            category=args.get("category"),
            limit=args.get("limit", 10),
        )
    if name == "memory_list":
        return memory_store.list_memory(
            category=args.get("category"),
            include_templates=bool(args.get("include_templates", False)),
        )
    if name == "memory_read":
        note = memory_store.read_memory(args.get("path", ""))
        note.pop("raw", None)
        return note
    if name == "memory_upsert":
        return memory_store.upsert_memory(
            category=args.get("category", ""),
            slug=args.get("slug", ""),
            title=args.get("title", ""),
            content=args.get("content", ""),
            tags=args.get("tags") or [],
            commit_message=args.get("commit_message"),
            auto_commit=True,
        )
    raise KeyError(f"Unknown tool: {name}")


def handle_request(msg: dict[str, Any]) -> dict[str, Any] | None:
    method = msg.get("method")
    req_id = msg.get("id")
    params = msg.get("params") or {}

    if req_id is None:
        return None

    if method == "initialize":
        requested_ver = params.get("protocolVersion")
        negotiated = (
            requested_ver
            if requested_ver in SUPPORTED_PROTOCOL_VERSIONS
            else "2024-11-05"
        )
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": negotiated,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        tool_name = params.get("name", "")
        tool_args = params.get("arguments") or {}
        if not isinstance(tool_args, dict):
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": "arguments must be an object"})}],
                    "isError": True,
                },
            }
        try:
            data = _call_tool(tool_name, tool_args)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}],
                    "isError": False,
                },
            }
        except KeyError as exc:
            return _error_response(req_id, -32601, str(exc))
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }

    return _error_response(req_id, -32601, f"Method not found: {method}")


def main() -> int:
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as exc:
            _write_message(_error_response(None, -32700, f"Parse error: {exc}"))
            continue
        if not isinstance(msg, dict):
            _write_message(_error_response(None, -32600, "Invalid Request"))
            continue
        try:
            resp = handle_request(msg)
        except Exception as exc:
            print(f"[personal-memory] internal error: {exc}", file=sys.stderr, flush=True)
            req_id = msg.get("id")
            resp = _error_response(req_id, -32603, f"Internal error: {exc}") if req_id is not None else None
        if resp is not None:
            _write_message(resp)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
