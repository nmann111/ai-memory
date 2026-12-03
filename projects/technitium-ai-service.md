---
title: Technitium DNS AI Service & MCP Server
category: projects
tags: [technitium, dns, mcp, ai-ops, security-hunting, electric-cyan]
updated: 2026-12-03
---

# Technitium DNS AI Service

Full-stack TypeScript AI operations service, DNS threat hunter, dark-ops console, and dual-transport MCP server for Technitium DNS Server v15+ (`d:\automation\technitium-ai-service`).

## Stack & Architecture
- **Runtime**: Node.js, TypeScript, Express, Zod, Vitest.
- **Capabilities**: Bearer-token Technitium client with auto session refresh, 34 typed tools (`read`/`write`/`destructive`), Shannon-entropy DGA & DNS tunneling detection, NXDOMAIN/SERVFAIL spike hunting, background scheduler, `TECHNITIUM_MOCK=true` sandbox.
- **Transports**: Streamable HTTP (`POST /mcp` on `:3100`) + Stdio (`npm run mcp:stdio`).

## Design Choices
- **Signature Theme (`ops-cyan`)**: `#090c11` canvas with `24px` cyan dot-matrix + emerald ambient glow, `#101620` surfaces, `#22d3ee` electric cyan accent.
- **Typography**: `Bricolage Grotesque` display (`TECHNITIUM // AI OPS`), `IBM Plex Sans` body, `JetBrains Mono` telemetry.
- **Layout**: Shared AI Ops shell (`.topbar`, `.nav-rail`, `.chat-stream`, `.trace-pill`, `.inline-approval`, SVG telemetry chart).
