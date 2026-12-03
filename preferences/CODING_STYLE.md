---
title: Personal Coding Style & Stack Defaults
category: preferences
tags: [coding-style, typescript, react, dotnet, sqlite, mcp, architecture]
updated: 2026-12-03
---

# Personal Coding Style & Stack Defaults

## Preferred Tech Stacks
- **Web Services & AI Ops Backends**: Node.js (`22.5+` / `24+`) + TypeScript (`tsx` for dev, `tsc --noEmit` for typechecking, `vitest` for tests), Express, and Zod schemas.
- **Frontend UIs**:
  - **Vanilla HTML/CSS/JS (`public/` or `wwwroot/`)** for focused ops consoles & zero-build deployments (`pfsense-ai-service`, `technitium-ai-service`, `server-monitor-live`, `it-toolkit`).
  - **React + Vite + TypeScript** (`lucide-react`, `react-router-dom`, `@xyflow/react`) for richer SPAs & visual editors (`localhub`, `workflow-engine/editor`).
- **Zero-Dependency & Local-First Bias**:
  - Prefer built-in `node:sqlite`, `node:http`, `node:crypto`, `node:zlib` when packaging standalone desktop/server bundles (`strata-desktop`, `strata-server`, `localhub`).
  - Use `better-sqlite3` (WAL mode + foreign keys) when an Express/TS backend needs fast synchronous SQLite (`workflow-engine`).
  - Use pure Python 3 stdlib where zero-dependency portability matters (`ai-memory`).
- **.NET Systems & Agents**: Pure .NET 10 / 11 with SQLite storage and self-contained `win-x64` single-file publish scripts (`server-monitor-live`).

## AI Service & MCP Architecture Pattern
- **Dual MCP Transports**: Expose both Streamable HTTP (`POST /mcp`) and standalone Stdio (`npm run mcp:stdio`).
- **Multi-Provider LLM Layer**: Support OpenAI, OpenRouter, Gemini, Ollama, LM Studio, custom OpenAI-compatible endpoints, plus a deterministic `mock` fallback.
- **Stateful Mock Sandbox (`*_MOCK=true`)**: Ship an in-memory realistic sandbox so UI, AI tools, and tests run cleanly without live infrastructure.
- **Approval-Tiered Tools**: Classify every tool as `read`, `write`, or `destructive`, governed by `APPROVAL_MODE` (`read-only`, `approve`, `approve-destructive`, `auto`).
