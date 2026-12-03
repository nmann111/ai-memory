---
title: LocalHub & Strata (Local Code Forge)
category: projects
tags: [localhub, strata, git-forge, react, node-sqlite, dark-mint]
updated: 2026-12-03
---

# LocalHub & Strata

Self-hosted, local GitHub-like code forge (`d:\automation\localhub`) packaged into zero-dependency standalone editions (`d:\automation\strata-desktop`, `d:\automation\strata-server`).

## Stack & Architecture
- **Backend**: Node.js (`22.5+` / `24+`), TypeScript, Express, built-in `node:sqlite`, `node:http`, `node:crypto`, `node:zlib` (standalone Strata editions require zero external `node_modules`).
- **Frontend**: React, Vite, TypeScript, `react-router-dom`, `lucide-react`, bespoke `styles.css`.
- **Capabilities**: Git Smart HTTP (`clone`/`fetch`/`pull`/`push`), user auth + PATs, repo permissions (`read`/`write`/`admin`), file/commit/diff viewers, issues, PRs, and Command Palette.

## Design Choices
- **Signature Theme (`strata-forge`)**: `#0b0c10` canvas with `24px` dot-matrix grid, `#12141c` surfaces, `#00f5a0` mint accent, `#ff5e7e` coral / `#4f8cff` cobalt / `#b388ff` purple semantics.
- **Navigation**: Sticky `.floating-dock` with `backdrop-filter: blur(14px)`, offset mint shadow, rotated diamond `.brand-mark`, and `Cmd/Ctrl+K` `.cmd-palette`.
- **Typography**: `Inter` + `JetBrains Mono` for code blocks, diffs, and `kbd` hints.
