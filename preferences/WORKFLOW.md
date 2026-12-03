---
title: Collaboration & Workflow Preferences
category: preferences
tags: [workflow, ai-ide, token-efficiency, testing, git, security]
updated: 2026-12-03
---

# Collaboration & Workflow Preferences

## Token & Context Discipline
- Locate symbols with `rg` / `grep` before reading files; read bounded line ranges (`<=150` lines).
- Batch independent searches and file reads in parallel.
- Exclude heavy/generated directories (`node_modules/`, `.venv/`, `dist/`, `build/`, `target/`, lockfiles) from searches and indexing.
- Keep responses concise and evidence-only (no echoing long diffs or unverified claims).

## Verification & Delivery
- Run `npm run typecheck`, `npm test`, `dotnet test`, or `unittest` after final edits and report only observed results.
- Keep diffs minimal and reuse existing helpers and patterns.
- Maintain multi-IDE compatibility (`AGENTS.md`, `CLAUDE.md`, `.cursor/`, `.github/`, `.windsurf/`, `.clinerules/`, `.roo/`, `.zed/`) using lean setup rules (`setup-agent`).

## Safety & Memory Hygiene
- Never commit secrets, API keys, tokens, passwords, or private host credentials into repositories or `ai-memory`.
- Distill design tokens, patterns, decisions, and 1-page project recaps into `ai-memory`—never dump raw chat logs.
