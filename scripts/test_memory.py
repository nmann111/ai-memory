#!/usr/bin/env python3
"""Unit and end-to-end MCP subprocess tests for personal-memory."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
import memory_store  # noqa: E402


class MemoryStoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        for d in memory_store.VALID_CATEGORIES:
            (self.repo / d).mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "-C", str(self.repo), "init"], check=True, capture_output=True)

        (self.repo / "design-style" / "DESIGN_SYSTEM.md").write_text(
            "---\ntitle: Personal Design System\ncategory: design-style\ntags: [dark-mode, tokens]\nupdated: 2026-12-03\n---\n\n# Personal Design System\n\nPrefer crisp dark-mode dashboards with cyan accents.\n",
            encoding="utf-8",
        )
        (self.repo / "preferences" / "CODING_STYLE.md").write_text(
            "---\ntitle: Coding Style\ncategory: preferences\ntags: [python, typescript]\nupdated: 2026-12-03\n---\n\n# Coding Style\n\nKeep functions small and strictly typed.\n",
            encoding="utf-8",
        )
        (self.repo / "projects" / "_TEMPLATE.md").write_text(
            "---\ntitle: Template\ncategory: projects\ntags: [template]\nupdated: YYYY-MM-DD\n---\n\n# Template\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_index_and_search_punctuation(self) -> None:
        stats = memory_store.ensure_index(repo_root=self.repo)
        self.assertEqual(stats["indexed"], 2)

        hits = memory_store.search_memory("dark-mode / cyan?", repo_root=self.repo)
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["path"], "design-style/DESIGN_SYSTEM.md")

        filtered = memory_store.search_memory("typed", category="design-style", repo_root=self.repo)
        self.assertEqual(filtered, [])

    def test_path_traversal_rejected(self) -> None:
        with self.assertRaises(ValueError):
            memory_store.read_memory("../etc/passwd", repo_root=self.repo)
        with self.assertRaises(ValueError):
            memory_store.read_memory("/etc/passwd", repo_root=self.repo)
        with self.assertRaises(ValueError):
            memory_store.read_memory(".git/config", repo_root=self.repo)

    def test_upsert_and_git_commit(self) -> None:
        res = memory_store.upsert_memory(
            category="projects",
            slug="LocalHub App!!",
            title="LocalHub Dashboard",
            content="## Stack\nReact + FastAPI with dark slate panels.",
            tags=["react", "dashboard"],
            repo_root=self.repo,
        )
        self.assertEqual(res["path"], "projects/localhub-app.md")
        self.assertTrue(res["created"])
        self.assertTrue(res["git"]["committed"])

        note = memory_store.read_memory("projects/localhub-app.md", repo_root=self.repo)
        self.assertEqual(note["title"], "LocalHub Dashboard")
        self.assertIn("FastAPI", note["content"])

        hits = memory_store.search_memory("slate", category="projects", repo_root=self.repo)
        self.assertEqual(len(hits), 1)

    def test_get_design_profile(self) -> None:
        profile = memory_store.get_design_profile(repo_root=self.repo)
        paths = [n["path"] for n in profile["core_notes"]]
        self.assertIn("design-style/DESIGN_SYSTEM.md", paths)
        self.assertIn("preferences/CODING_STYLE.md", paths)


class McpSubprocessTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        for d in memory_store.VALID_CATEGORIES:
            (self.repo / d).mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "-C", str(self.repo), "init"], check=True, capture_output=True)
        (self.repo / "design-style" / "DESIGN_SYSTEM.md").write_text(
            "---\ntitle: Personal Design System\ncategory: design-style\ntags: [minimal]\nupdated: 2026-12-03\n---\n\n# Personal Design System\n\nGrid-aligned minimal UI.\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_mcp_stdio_lifecycle_and_all_tools(self) -> None:
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "test", "version": "1.0"}}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "memory_get_design_profile", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "memory_upsert", "arguments": {"category": "decisions", "slug": "use-sqlite-fts5", "title": "Use SQLite FTS5", "content": "Zero-dependency local full-text search.", "tags": ["sqlite", "fts5"]}}},
            {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "memory_list", "arguments": {}}},
            {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "memory_search", "arguments": {"query": "zero-dependency"}}},
            {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "memory_read", "arguments": {"path": "decisions/use-sqlite-fts5.md"}}},
        ]
        stdin_payload = "\n".join(json.dumps(r) for r in requests) + "\n"
        env = dict(os.environ, MEMORY_REPO_ROOT=str(self.repo))

        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "memory_mcp.py")],
            input=stdin_payload,
            capture_output=True,
            text=True,
            env=env,
            timeout=15,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        lines = [json.loads(line) for line in proc.stdout.strip().splitlines() if line.strip()]
        self.assertEqual([m["id"] for m in lines], [1, 2, 3, 4, 5, 6, 7])
        self.assertEqual(lines[0]["result"]["protocolVersion"], "2025-03-26")

        tool_names = {t["name"] for t in lines[1]["result"]["tools"]}
        self.assertEqual(
            tool_names,
            {
                "memory_get_design_profile",
                "memory_search",
                "memory_list",
                "memory_read",
                "memory_upsert",
            },
        )

        for resp in lines[2:]:
            self.assertFalse(resp["result"]["isError"], msg=resp)

        search_hits = json.loads(lines[5]["result"]["content"][0]["text"])
        self.assertEqual(search_hits[0]["path"], "decisions/use-sqlite-fts5.md")
        read_doc = json.loads(lines[6]["result"]["content"][0]["text"])
        self.assertEqual(read_doc["title"], "Use SQLite FTS5")


if __name__ == "__main__":
    unittest.main()
