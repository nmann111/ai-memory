---
title: pfSense AI Operations Service & MCP Server
category: projects
tags: [pfsense, firewall, ssh, mcp, ai-ops, tactical-orange]
updated: 2026-12-03
---

# pfSense AI Operations Service

TypeScript AI operations service, perimeter security analyzer, tactical web console, and dual-transport MCP server for pfSense (`d:\automation\pfsense-ai-service`) connecting over SSH with zero pfSense packages required.

## Stack & Architecture
- **Runtime**: Node.js, TypeScript, Express, `ssh2`, Zod, Vitest.
- **Safety**: Base64-encoded JSON piped to `/usr/local/bin/php -q` (no shell interpolation), native `write_config()` + `filter_configure()`, anti-lockout guards, 35 typed tools across 4 `APPROVAL_MODE` levels, plus stateful `PFSENSE_MOCK=true` sandbox.
- **Transports**: Streamable HTTP (`POST /mcp` on `:3200`) + Stdio (`npm run mcp:stdio`), multi-provider LLM client.

## Design Choices
- **Signature Theme (`ops-orange`)**: `#0b0c10` canvas with `32px` tactical grid + corner radial glow, `#12151c` surfaces, `#ff6b2b` tactical orange primary, `#10b981`/`#f59e0b`/`#f43f5e`/`#38bdf8` semantics.
- **Typography**: `Chakra Petch` display (`PFSENSE // AI OPS`), `IBM Plex Sans` body, `JetBrains Mono` telemetry.
- **Layout**: `.topbar` + `.nav-rail` with monospace `.nav-code` + 6-tab `.viewport` featuring inline tool traces and approval cards.
