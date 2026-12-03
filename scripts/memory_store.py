#!/usr/bin/env python3
"""Core SQLite FTS5 memory store for the personal AI memory repository."""

from __future__ import annotations

import datetime as dt
import os
import re
import shutil
import sqlite3
import subprocess
from pathlib import Path
from typing import Any

VALID_CATEGORIES = (
    "design-style",
    "projects",
    "preferences",
    "decisions",
    "chats",
)

CORE_PROFILE_PATHS = (
    "design-style/DESIGN_SYSTEM.md",
    "design-style/UI_PATTERNS.md",
    "preferences/CODING_STYLE.md",
    "preferences/WORKFLOW.md",
)

EXCLUDED_DIRS = {".git", ".index", "scripts", "__pycache__"}
EXCLUDED_FILENAMES = {"README.md", "_TEMPLATE.md"}


def get_repo_root() -> Path:
    """Return the active memory repository root, honoring MEMORY_REPO_ROOT."""
    env_root = os.environ.get("MEMORY_REPO_ROOT")
    if env_root:
        return Path(env_root).expanduser().resolve()
    return Path(__file__).resolve().parent.parent


def get_index_path(repo_root: Path | None = None) -> Path:
    """Return the SQLite FTS5 database path for the repository."""
    root = repo_root or get_repo_root()
    return root / ".index" / "memory.db"


REPO_ROOT = get_repo_root()
INDEX_PATH = get_index_path(REPO_ROOT)


def _normalize_tags(raw: Any) -> list[str]:
    if raw is None:
        return []
    if isinstance(raw, list):
        items = [str(x).strip() for x in raw]
    else:
        text = str(raw).strip()
        if text.startswith("[") and text.endswith("]"):
            text = text[1:-1]
        items = [part.strip().strip('"').strip("'") for part in text.split(",")]
    seen: list[str] = []
    for item in items:
        if item and item not in seen:
            seen.append(item)
    return seen


def parse_frontmatter(raw_text: str) -> tuple[dict[str, Any], str]:
    """Parse lightweight YAML-like frontmatter and return (metadata, body)."""
    text = raw_text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, text

    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        if text.endswith("\n---"):
            end_idx = len(text) - 4
            body = ""
        else:
            return {}, text
    else:
        body = text[end_idx + 5 :]

    header = text[4:end_idx]
    meta: dict[str, Any] = {}
    current_list_key: str | None = None

    for line in header.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key is not None:
            meta.setdefault(current_list_key, []).append(
                stripped[2:].strip().strip('"').strip("'")
            )
            continue
        current_list_key = None
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if not val:
            meta[key] = []
            current_list_key = key
        elif key == "tags":
            meta[key] = _normalize_tags(val)
        else:
            meta[key] = val.strip('"').strip("'")

    if "tags" in meta:
        meta["tags"] = _normalize_tags(meta["tags"])
    return meta, body.lstrip("\n")


def serialize_note(
    title: str,
    category: str,
    tags: list[str],
    updated: str,
    body: str,
) -> str:
    """Serialize a markdown note with consistent YAML frontmatter."""
    clean_tags = ", ".join(_normalize_tags(tags))
    clean_title = title.replace("\n", " ").strip()
    clean_body = body.replace("\r\n", "\n").strip()
    lines = [
        "---",
        f"title: {clean_title}",
        f"category: {category}",
        f"tags: [{clean_tags}]",
        f"updated: {updated}",
        "---",
        "",
        clean_body,
        "",
    ]
    return "\n".join(lines)


def _derive_title(rel_path: str, meta: dict[str, Any], body: str) -> str:
    if meta.get("title"):
        return str(meta["title"])
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("# "):
            return s[2:].strip()
    return Path(rel_path).stem.replace("-", " ").replace("_", " ").title()


def _derive_category(rel_path: str, meta: dict[str, Any]) -> str:
    if meta.get("category") and str(meta["category"]) in VALID_CATEGORIES:
        return str(meta["category"])
    parts = Path(rel_path).parts
    if parts and parts[0] in VALID_CATEGORIES:
        return parts[0]
    return "general"


def resolve_safe_rel_path(rel_path: str, repo_root: Path | None = None) -> tuple[Path, str]:
    """Validate and resolve a relative markdown path inside the memory repo."""
    if not rel_path or not isinstance(rel_path, str):
        raise ValueError("Path must be a non-empty relative string.")

    cleaned = rel_path.replace("\\", "/").strip()
    if cleaned.startswith("/") or re.match(r"^[A-Za-z]:", cleaned):
        raise ValueError("Absolute paths are not allowed.")

    rel = Path(cleaned)
    if ".." in rel.parts:
        raise ValueError("Path traversal ('..') is not allowed.")
    if any(part in {".git", ".index"} for part in rel.parts):
        raise ValueError("Access to internal directories is not allowed.")
    if rel.suffix.lower() != ".md":
        raise ValueError("Only markdown (.md) files are supported.")

    root = (repo_root or get_repo_root()).resolve()
    target = (root / rel).resolve()
    try:
        target.relative_to(root)
    except ValueError as exc:
        raise ValueError("Resolved path escapes repository root.") from exc

    return target, rel.as_posix()


def _iter_markdown_files(
    repo_root: Path, include_templates: bool = False
) -> list[tuple[Path, str]]:
    results: list[tuple[Path, str]] = []
    if not repo_root.exists():
        return results

    for dirpath, dirnames, filenames in os.walk(repo_root):
        dirnames[:] = sorted(
            d for d in dirnames if d not in EXCLUDED_DIRS and not d.startswith(".")
        )
        for fname in sorted(filenames):
            if not fname.endswith(".md"):
                continue
            if not include_templates and fname in EXCLUDED_FILENAMES:
                continue
            full = Path(dirpath) / fname
            rel = full.relative_to(repo_root).as_posix()
            results.append((full, rel))
    return results


def _connect_db(index_path: Path) -> sqlite3.Connection:
    index_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(index_path))
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS files (
            path TEXT PRIMARY KEY,
            mtime_ns INTEGER NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            tags TEXT NOT NULL,
            updated TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE VIRTUAL TABLE IF NOT EXISTS docs_fts USING fts5(
            path UNINDEXED,
            title,
            category,
            tags,
            body,
            tokenize='porter unicode61'
        )
        """
    )
    return conn


def ensure_index(force: bool = False, repo_root: Path | None = None) -> dict[str, int]:
    """Incrementally synchronize the SQLite FTS5 index with repository markdown files."""
    root = (repo_root or get_repo_root()).resolve()
    index_path = get_index_path(root)
    current_files = _iter_markdown_files(root, include_templates=False)
    current_map = {rel: full for full, rel in current_files}

    conn = _connect_db(index_path)
    try:
        if force:
            conn.execute("DELETE FROM files")
            conn.execute("DELETE FROM docs_fts")

        existing = {
            row["path"]: row["mtime_ns"]
            for row in conn.execute("SELECT path, mtime_ns FROM files").fetchall()
        }

        removed = 0
        updated = 0

        for stale_path in set(existing) - set(current_map):
            conn.execute("DELETE FROM files WHERE path = ?", (stale_path,))
            conn.execute("DELETE FROM docs_fts WHERE path = ?", (stale_path,))
            removed += 1

        for full, rel in current_files:
            stat = full.stat()
            mtime_ns = stat.st_mtime_ns
            if not force and existing.get(rel) == mtime_ns:
                continue

            raw = full.read_text(encoding="utf-8")
            meta, body = parse_frontmatter(raw)
            title = _derive_title(rel, meta, body)
            category = _derive_category(rel, meta)
            tags_list = _normalize_tags(meta.get("tags"))
            tags_str = ", ".join(tags_list)
            updated_str = str(meta.get("updated") or dt.date.fromtimestamp(stat.st_mtime).isoformat())

            conn.execute(
                """
                INSERT INTO files(path, mtime_ns, title, category, tags, updated)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(path) DO UPDATE SET
                    mtime_ns = excluded.mtime_ns,
                    title = excluded.title,
                    category = excluded.category,
                    tags = excluded.tags,
                    updated = excluded.updated
                """,
                (rel, mtime_ns, title, category, tags_str, updated_str),
            )
            conn.execute("DELETE FROM docs_fts WHERE path = ?", (rel,))
            conn.execute(
                "INSERT INTO docs_fts(path, title, category, tags, body) VALUES (?, ?, ?, ?, ?)",
                (rel, title, category, tags_str, body),
            )
            updated += 1

        conn.commit()
        total = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
        return {"indexed": total, "updated": updated, "removed": removed}
    finally:
        conn.close()


def _validate_optional_category(category: str | None) -> str | None:
    if category is None or category == "":
        return None
    if category not in VALID_CATEGORIES:
        raise ValueError(
            f"Invalid category '{category}'. Must be one of: {', '.join(VALID_CATEGORIES)}"
        )
    return category


def _build_fts_query(query: str) -> tuple[str, list[str]]:
    tokens = re.findall(r"[A-Za-z0-9_]+", query)
    if not tokens:
        return "", []
    fts_expr = " ".join(f'"{tok}"' for tok in tokens)
    return fts_expr, tokens


def search_memory(
    query: str,
    category: str | None = None,
    limit: int = 10,
    repo_root: Path | None = None,
) -> list[dict[str, Any]]:
    """Search memory notes using SQLite FTS5 BM25 ranking with safe fallback."""
    if not query or not query.strip():
        raise ValueError("Search query must not be empty.")
    cat = _validate_optional_category(category)
    bounded_limit = max(1, min(int(limit), 50))

    root = (repo_root or get_repo_root()).resolve()
    ensure_index(repo_root=root)
    conn = _connect_db(get_index_path(root))

    try:
        fts_expr, tokens = _build_fts_query(query)
        rows: list[sqlite3.Row] = []

        if fts_expr:
            sql = """
                SELECT
                    f.path,
                    f.title,
                    f.category,
                    f.tags,
                    f.updated,
                    bm25(docs_fts, 3.0, 1.5, 2.0, 1.0) AS score,
                    snippet(docs_fts, 4, '[', ']', '...', 24) AS snippet
                FROM docs_fts
                JOIN files f ON f.path = docs_fts.path
                WHERE docs_fts MATCH ?
            """
            params: list[Any] = [fts_expr]
            if cat:
                sql += " AND f.category = ?"
                params.append(cat)
            sql += " ORDER BY score ASC LIMIT ?"
            params.append(bounded_limit)
            rows = conn.execute(sql, params).fetchall()

            if not rows and len(tokens) > 1:
                or_expr = " OR ".join(f'"{tok}"' for tok in tokens)
                params[0] = or_expr
                rows = conn.execute(sql, params).fetchall()

        if not rows:
            like_pattern = f"%{query.strip()}%"
            sql_like = """
                SELECT
                    f.path,
                    f.title,
                    f.category,
                    f.tags,
                    f.updated,
                    0.0 AS score,
                    substr(d.body, 1, 200) AS snippet
                FROM docs_fts d
                JOIN files f ON f.path = d.path
                WHERE (f.title LIKE ? OR f.tags LIKE ? OR d.body LIKE ?)
            """
            like_params: list[Any] = [like_pattern, like_pattern, like_pattern]
            if cat:
                sql_like += " AND f.category = ?"
                like_params.append(cat)
            sql_like += " ORDER BY f.updated DESC, f.path ASC LIMIT ?"
            like_params.append(bounded_limit)
            rows = conn.execute(sql_like, like_params).fetchall()

        results: list[dict[str, Any]] = []
        for row in rows:
            results.append(
                {
                    "path": row["path"],
                    "title": row["title"],
                    "category": row["category"],
                    "tags": _normalize_tags(row["tags"]),
                    "updated": row["updated"],
                    "score": round(float(row["score"]), 4),
                    "snippet": re.sub(r"\s+", " ", str(row["snippet"] or "")).strip(),
                }
            )
        return results
    finally:
        conn.close()


def list_memory(
    category: str | None = None,
    include_templates: bool = False,
    repo_root: Path | None = None,
) -> list[dict[str, Any]]:
    """List notes in the memory repository sorted by category and path."""
    cat = _validate_optional_category(category)
    root = (repo_root or get_repo_root()).resolve()
    ensure_index(repo_root=root)

    entries: list[dict[str, Any]] = []
    for full, rel in _iter_markdown_files(root, include_templates=include_templates):
        raw = full.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        note_cat = _derive_category(rel, meta)
        if cat and note_cat != cat:
            continue
        entries.append(
            {
                "path": rel,
                "title": _derive_title(rel, meta, body),
                "category": note_cat,
                "tags": _normalize_tags(meta.get("tags")),
                "updated": str(
                    meta.get("updated")
                    or dt.date.fromtimestamp(full.stat().st_mtime).isoformat()
                ),
            }
        )

    entries.sort(key=lambda item: (item["category"], item["path"]))
    return entries


def read_memory(rel_path: str, repo_root: Path | None = None) -> dict[str, Any]:
    """Read a markdown note safely by relative path."""
    root = (repo_root or get_repo_root()).resolve()
    target, normalized_rel = resolve_safe_rel_path(rel_path, repo_root=root)
    if not target.is_file():
        raise FileNotFoundError(f"Memory note not found: {normalized_rel}")

    raw = target.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)
    return {
        "path": normalized_rel,
        "title": _derive_title(normalized_rel, meta, body),
        "category": _derive_category(normalized_rel, meta),
        "tags": _normalize_tags(meta.get("tags")),
        "updated": str(
            meta.get("updated")
            or dt.date.fromtimestamp(target.stat().st_mtime).isoformat()
        ),
        "content": body,
        "raw": raw,
    }


def sanitize_slug(slug: str) -> str:
    """Normalize a note slug into safe [a-z0-9_-] characters."""
    cleaned = slug.strip().lower()
    if cleaned.endswith(".md"):
        cleaned = cleaned[:-3]
    cleaned = re.sub(r"[^a-z0-9_-]+", "-", cleaned)
    cleaned = re.sub(r"-{2,}", "-", cleaned).strip("-_")
    if not cleaned or cleaned == "_template" or cleaned == "template":
        raise ValueError("Slug must contain alphanumeric characters and cannot be '_template'.")
    return cleaned


def _git_commit_file(root: Path, rel_path: str, message: str) -> dict[str, Any]:
    if not (root / ".git").exists():
        return {"committed": False, "reason": "not_a_git_repo"}

    subprocess.run(
        ["git", "-C", str(root), "add", "--", rel_path],
        check=True,
        capture_output=True,
        text=True,
    )
    status = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain", "--", rel_path],
        check=True,
        capture_output=True,
        text=True,
    )
    if not status.stdout.strip():
        return {"committed": False, "reason": "no_changes"}

    cmd = ["git", "-C", str(root), "commit", "-m", message, "--", rel_path]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        fallback = subprocess.run(
            [
                "git",
                "-C",
                str(root),
                "-c",
                "user.name=nic",
                "-c",
                "user.email=nic@local.wsl",
                "commit",
                "-m",
                message,
                "--",
                rel_path,
            ],
            capture_output=True,
            text=True,
        )
        if fallback.returncode != 0:
            raise RuntimeError(f"git commit failed: {fallback.stderr.strip()}")
    rev = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    )
    return {"committed": True, "commit": rev.stdout.strip()}


def upsert_memory(
    category: str,
    slug: str,
    title: str,
    content: str,
    tags: list[str] | None = None,
    commit_message: str | None = None,
    auto_commit: bool = True,
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Create or update a distilled memory note, reindex, and optionally commit."""
    cat = _validate_optional_category(category)
    if not cat:
        raise ValueError("Category is required.")
    if not title or not title.strip():
        raise ValueError("Title must not be empty.")
    if not content or not content.strip():
        raise ValueError("Content must not be empty.")

    safe_slug = sanitize_slug(slug)
    rel_path = f"{cat}/{safe_slug}.md"
    root = (repo_root or get_repo_root()).resolve()
    target, normalized_rel = resolve_safe_rel_path(rel_path, repo_root=root)

    _, clean_body = parse_frontmatter(content)
    updated_date = dt.date.today().isoformat()
    serialized = serialize_note(
        title=title,
        category=cat,
        tags=tags or [],
        updated=updated_date,
        body=clean_body,
    )

    existed = target.exists()
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(serialized)

    index_stats = ensure_index(repo_root=root)
    git_result: dict[str, Any] = {"committed": False, "reason": "auto_commit_disabled"}
    if auto_commit:
        msg = commit_message or f"memory({cat}): {'update' if existed else 'add'} {safe_slug}"
        git_result = _git_commit_file(root, normalized_rel, msg)

    return {
        "path": normalized_rel,
        "title": title.strip(),
        "category": cat,
        "tags": _normalize_tags(tags),
        "updated": updated_date,
        "created": not existed,
        "index": index_stats,
        "git": git_result,
    }


def get_design_profile(repo_root: Path | None = None) -> dict[str, Any]:
    """Return the user's core design system, UI patterns, and coding/workflow preferences."""
    root = (repo_root or get_repo_root()).resolve()
    ensure_index(repo_root=root)

    core_notes: list[dict[str, Any]] = []
    for rel in CORE_PROFILE_PATHS:
        full = root / rel
        if full.is_file():
            note = read_memory(rel, repo_root=root)
            note.pop("raw", None)
            core_notes.append(note)

    all_style_and_prefs = [
        item["path"]
        for item in list_memory(repo_root=root)
        if item["category"] in {"design-style", "preferences"}
        and item["path"] not in CORE_PROFILE_PATHS
    ]

    return {
        "repo_root": str(root),
        "core_notes": core_notes,
        "additional_style_and_preference_paths": all_style_and_prefs,
    }


def doctor(repo_root: Path | None = None) -> dict[str, Any]:
    """Report repository health, index counts, SQLite FTS5 status, and available tools."""
    root = (repo_root or get_repo_root()).resolve()
    index_stats = ensure_index(repo_root=root)

    git_status = "not_a_git_repo"
    if (root / ".git").exists():
        proc = subprocess.run(
            ["git", "-C", str(root), "status", "--porcelain"],
            capture_output=True,
            text=True,
        )
        git_status = "clean" if proc.returncode == 0 and not proc.stdout.strip() else "dirty"

    tools = {
        name: shutil.which(name)
        for name in ("git", "rg", "jq", "sqlite3", "python3")
    }

    return {
        "repo_root": str(root),
        "index_path": str(get_index_path(root)),
        "git_status": git_status,
        "indexed_files": index_stats["indexed"],
        "sqlite_version": sqlite3.sqlite_version,
        "fts5_available": True,
        "tools": tools,
    }
