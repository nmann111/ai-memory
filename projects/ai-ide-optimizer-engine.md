---
title: Universal AI IDE Optimization Engine & Setup Agent
category: projects
tags: [ai-ide-optimizer, ai_reaserch, setup-agent, python, mcp, token-efficiency]
updated: 2026-12-03
---

# Universal AI IDE Optimization Engine

Modular, zero-dependency Python engine (`d:\automation\builds\ai_reaserch`) paired with an AI-native Setup Agent (`d:\automation\setup-agent`) to cut token overhead and speed up indexing across all major AI IDEs.

## Stack & Architecture
- **Engine (`engine/cli.py`)**: Pure Python CLI supporting `list-ides`, `audit`, `apply` (`--dry-run` safe by default), and `sync`.
- **Supported IDEs**: Antigravity (`.agent/rules/`, `AGENTS.md`), Cursor (`.cursor/rules/*.mdc`, `.cursorignore`), VS Code Copilot (`.github/copilot-instructions.md`, `.copilotignore`), Claude Code (`CLAUDE.md`, `.claude/settings.json`, `.mcp.json`), Windsurf (`.windsurf/rules/`, `.codeiumignore`), Cline/Roo (`.clinerules/`, `.roo/rules/`, `.clineignore`), and Codex/Zed (`AGENTS.md`, `.zed/settings.json`).
- **MCP Token Profiles (`mcp/`)**: Curated `minimal`, `fullstack`, and `backend-data` profiles to keep tool injection lean.
