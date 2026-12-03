---
title: Workflow Engine (DAG Automation & Visual Editor)
category: projects
tags: [workflow-engine, automation, dag, xyflow, react, sqlite, light-mode]
updated: 2026-12-03
---

# Workflow Engine

Lightweight open-source n8n alternative with a DAG execution engine and visual flow editor (`d:\automation\workflow-engine`).

## Stack & Architecture
- **Backend**: Express, TypeScript, `better-sqlite3` (WAL + foreign keys), `yaml`, `uuid`; topological-sort DAG executor with retries, SSE streaming, 5-field cron scheduler, SSRF-protected HTTP node, and sandboxed `node:vm` transform node.
- **Frontend**: React, Vite, TypeScript, `@xyflow/react` (`editor/`).

## Design Choices
- **Light Canvas Exception**: Crisp `#f1f5f9` slate background with `#0f172a` text, `#6366f1` indigo focus rings, `Inter` typography, and `.wf-card` hover elevation (`0.15s–0.18s ease`) optimized for visual node-graph legibility.
