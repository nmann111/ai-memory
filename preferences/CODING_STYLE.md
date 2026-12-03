---
title: Personal Coding Style & Stack Defaults
category: preferences
tags: [coding-style, typescript, react, nextjs, python, rust, dotnet, sqlite, mcp, architecture]
updated: 2026-12-03
---

# Personal Coding Style & Stack Defaults

## Preferred Tech Stacks
- **Web Services & AI Ops Backends**: Node.js (`22.5+` / `24+`) + TypeScript (`tsx` for dev, `tsc --noEmit` for typechecking, `vitest` for tests), Express, and Zod schemas.
- **Frontend UIs**:
  - **Vanilla HTML/CSS/JS (`public/` or `wwwroot/`)** for focused ops consoles & zero-build deployments (`pfsense-ai-service`, `technitium-ai-service`, `server-monitor-live`, `it-toolkit`, `eng-kit-pure-html`).
  - **React + Vite + TypeScript** (`lucide-react`, `react-router-dom`, `@xyflow/react`) for SPAs & visual flow editors (`localhub`, `workflow-engine/editor`).
  - **Next.js Full-Stack Toolkits** (Next.js 16 + React 19 + TypeScript + Tailwind CSS v4 + `framer-motion` + `lucide-react` + `next-auth` + Playwright E2E) for multi-module engineering portals (`engineer-toolkit`), often paired with a standalone pure-HTML prototype.
- **Zero-Dependency & Local-First Bias**:
  - Prefer built-in `node:sqlite`, `node:http`, `node:crypto`, `node:zlib` when packaging standalone desktop/server bundles (`strata-desktop`, `strata-server`, `localhub`).
  - Use `better-sqlite3` (WAL mode + foreign keys) when an Express/TS backend needs fast synchronous SQLite (`workflow-engine`).
  - Use pure Python 3 stdlib for portable local services, CLIs, and security tools (`ai_reaserch`, `redaction-service`, `pc-optimizer`, `webforge`, `ai-memory`).
- **Systems & Native**:
  - Pure .NET 10 / 11 with SQLite storage and self-contained `win-x64` single-file publish scripts (`server-monitor-live`).
  - Native Win32 metrics services (`win_server_metrics`) and Rust Cargo workspaces for capability-based systems work (`aether-os`).

## AI Service & MCP Architecture Pattern
- **Dual MCP Transports**: Expose both Streamable HTTP (`POST /mcp`) and standalone Stdio (`npm run mcp:stdio`), or build focused `@modelcontextprotocol/sdk` + `zod` / Python MCP bridges (`mcp-api-proxy`, `image-gen-mcp`, `mcp-servers/*`).
- **Multi-Provider LLM Layer**: Support OpenAI, OpenRouter, Gemini, Ollama, LM Studio, custom OpenAI-compatible endpoints, plus a deterministic `mock` fallback.
- **Stateful Mock Sandbox (`*_MOCK=true`)**: Ship an in-memory realistic sandbox so UI, AI tools, and tests run cleanly without live infrastructure.
- **Approval-Tiered Tools**: Classify every tool as `read`, `write`, or `destructive`, governed by `APPROVAL_MODE` (`read-only`, `approve`, `approve-destructive`, `auto`).
