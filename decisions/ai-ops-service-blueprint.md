---
title: Dual-Transport MCP + Mock-Sandbox Blueprint for Infrastructure AI Services
category: decisions
tags: [decision, mcp, ai-ops, security, sandbox]
updated: 2026-12-03
---

# Decision: Reusable AI Ops Service Blueprint

## Context
Infrastructure automation services (`pfsense-ai-service`, `technitium-ai-service`) need to work safely with both AI agents (Antigravity/MCP) and human operators (Web UI) without requiring live production hardware during development.

## Decision
Standardize infrastructure AI services on:
1. **Dual MCP Server**: Streamable HTTP (`POST /mcp`) + standalone Stdio (`npm run mcp:stdio`).
2. **Typed Safety Tiers**: Zod-validated tools tagged `read` / `write` / `destructive` behind configurable `APPROVAL_MODE` (`approve` by default).
3. **Stateful Mock Sandbox**: `*_MOCK=true` env flag enabling realistic in-memory simulation for testing and demos.
4. **Dark Ops Web Console**: `.topbar` + `.nav-rail` + AI Command Center with inline tool traces and approval cards.

## Consequences
- New infrastructure AI tools can be scaffolded quickly with consistent security guardrails, testability, and familiar operator UX.
