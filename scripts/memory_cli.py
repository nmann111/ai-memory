#!/usr/bin/env python3
"""Command-line interface for the personal AI memory repository."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import memory_store  # noqa: E402


def _print_json(data: object, pretty: bool) -> None:
    if pretty:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(json.dumps(data, ensure_ascii=False))


def main(argv: list[str] | None = None) -> int:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")

    parser = argparse.ArgumentParser(description="Personal AI Memory CLI", parents=[common])
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("doctor", parents=[common], help="Check repository and index health")

    p_reindex = sub.add_parser("reindex", parents=[common], help="Rebuild or refresh the FTS5 index")
    p_reindex.add_argument("--force", action="store_true", help="Force full reindex")

    p_search = sub.add_parser("search", parents=[common], help="Search memory notes")
    p_search.add_argument("query", help="Search query")
    p_search.add_argument("--category", choices=memory_store.VALID_CATEGORIES, default=None)
    p_search.add_argument("--limit", type=int, default=10)

    p_list = sub.add_parser("list", parents=[common], help="List memory notes")
    p_list.add_argument("--category", choices=memory_store.VALID_CATEGORIES, default=None)
    p_list.add_argument("--include-templates", action="store_true")

    p_read = sub.add_parser("read", parents=[common], help="Read a memory note by relative path")
    p_read.add_argument("path", help="Relative markdown path (e.g. design-style/DESIGN_SYSTEM.md)")

    p_upsert = sub.add_parser("upsert", parents=[common], help="Create or update a memory note")
    p_upsert.add_argument("--category", required=True, choices=memory_store.VALID_CATEGORIES)
    p_upsert.add_argument("--slug", required=True)
    p_upsert.add_argument("--title", required=True)
    group = p_upsert.add_mutually_exclusive_group(required=True)
    group.add_argument("--content", help="Markdown content body")
    group.add_argument("--stdin", action="store_true", help="Read markdown content from stdin")
    p_upsert.add_argument("--tags", default="", help="Comma-separated tags")
    p_upsert.add_argument("--commit-message", default=None)
    p_upsert.add_argument("--no-commit", action="store_true")

    sub.add_parser("profile", parents=[common], help="Get core design system and preference profile")

    args = parser.parse_args(argv)

    try:
        if args.command == "doctor":
            result = memory_store.doctor()
        elif args.command == "reindex":
            result = memory_store.ensure_index(force=args.force)
        elif args.command == "search":
            result = memory_store.search_memory(
                query=args.query, category=args.category, limit=args.limit
            )
        elif args.command == "list":
            result = memory_store.list_memory(
                category=args.category, include_templates=args.include_templates
            )
        elif args.command == "read":
            result = memory_store.read_memory(args.path)
            result.pop("raw", None)
        elif args.command == "upsert":
            body = sys.stdin.read() if args.stdin else args.content
            tags = [t.strip() for t in args.tags.split(",") if t.strip()]
            result = memory_store.upsert_memory(
                category=args.category,
                slug=args.slug,
                title=args.title,
                content=body,
                tags=tags,
                commit_message=args.commit_message,
                auto_commit=not args.no_commit,
            )
        elif args.command == "profile":
            result = memory_store.get_design_profile()
        else:
            parser.error(f"Unknown command: {args.command}")
            return 2

        _print_json(result, args.pretty)
        return 0
    except Exception as exc:
        _print_json({"error": str(exc)}, args.pretty)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
