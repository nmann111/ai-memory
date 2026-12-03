---
title: Personal Design System
category: design-style
tags: [design-system, dark-mode, tokens, typography, layout, css]
updated: 2026-12-03
---

# Personal Design System

Distilled from existing applications across `d:\automation` (`localhub` / `strata`, `pfsense-ai-service`, `technitium-ai-service`, `server-monitor-live`, `workflow-engine`, and `builds/` tools).

## Core Aesthetic: Dark Ops & Precision Technical Craft
- **Dark-mode-first** across developer tools, infrastructure consoles, and monitoring dashboards—never flat `#000000` void or generic sterile templates.
- **Layered slate/obsidian surfaces** paired with subtle atmospheric backdrops (24px dot-matrix grids, 32px tactical line grids, or soft corner radial glows).
- **Sharp structural framing**: `1px` low-opacity borders (`--border`) with brighter hover/focus borders (`--border-bright` / `--border-strong`), crisp typography, and high-contrast monospace telemetry.

## Base Surface & Border Architecture
- **Canvas (`--bg` / `--bg-canvas`)**: Deep midnight obsidian (`#070b14`, `#090c11`, `#0b0c10`).
- **Primary Surface (`--surface` / `--bg-surface`)**: `#101620`, `#12141c`, `#12151c`, or translucent glass `rgba(17, 25, 40, 0.72–0.82)` with `backdrop-filter: blur(14–16px)`.
- **Elevated / Hover (`--surface-2` / `--bg-elevated`)**: `#151d2a`, `#181c26`, `#1a1d28`, `#212735`.
- **Borders**: Subtle `1px` `#1e293b`–`#252b3b` or `rgba(255, 255, 255, 0.08–0.11)`, elevating to `#334155` / `#364156` / `rgba(255, 255, 255, 0.24)` on hover/focus.
- **Text Hierarchy**:
  - Primary: `#f8fafc`, `#edf1f7`, `#e6edf5`, `#e2e8f0`
  - Secondary / Muted: `#94a3b8`, `#9aa5b8`, `#8b9bb4`
  - Faint / Labels: `#64748b`, `#67748b`, `#6c6c82`

## Domain-Tuned Accent Palettes (4 Signatures + 1 Light Exception)
1. **Code Forge / Tactical Neo-Brutalist** (`localhub`, `strata`):
   - Primary accent `#00f5a0` (`#34ffb8` hover), supporting `#ff5e7e` coral, `#4f8cff` cobalt, `#b388ff` purple.
   - Tight `3px–4px` border radius, `24px` dot-matrix backdrop, crisp offset dock shadow `4px 4px 0px rgba(0, 245, 160, 0.18)`.
2. **AI Ops Console** (`pfsense-ai-service`, `technitium-ai-service`):
   - Domain primary: Tactical Orange `#ff6b2b` (firewall/perimeter) OR Electric Cyan `#22d3ee` (DNS/network ops).
   - Shared semantics: `#10b981` emerald, `#f59e0b` amber, `#f43f5e` crimson, `#38bdf8` sky.
3. **Enterprise NOC** (`server-monitor-live`, `sentinel-monitor`):
   - Primary `#3b82f6` cobalt (`#2563eb` hover) + `#06b6d4` info cyan, `8px` radius, `#10b981` success / `#f59e0b` warning / `#ef4444` danger.
4. **Studio / Knowledge Glass** (`web-obsidian`, `nexusfs`, `it-toolkit`, `git_ai_tool`, `ai-staff`, `diagram-builder`):
   - Primary Violet/Indigo `#8b5cf6` / `#a78bfa` / `#6366f1` paired with Cyan `#22d3ee` / `#06b6d4`, `12–14px` radii, translucent panels, optional `[data-theme="light"]` toggle.
5. **Node-Graph Light Exception** (`workflow-engine/editor`):
   - High-legibility slate canvas `#f1f5f9`, `#0f172a` ink, `#6366f1` indigo focus rings for bright flow/DAG canvases.

## Typography
- **Universal Monospace**: `"JetBrains Mono", ui-monospace, "Cascadia Code", Consolas, monospace` — used everywhere for code, diffs, nav codes, metrics, `kbd` shortcuts, and status pills.
- **Primary UI Sans**: `"Inter"` (forges, NOC, studios) or `"IBM Plex Sans"` (AI Ops consoles), `13.5px–14px` base, `1.45–1.5` line-height, `-webkit-font-smoothing: antialiased`.
- **Display Headings (by domain)**: `"Chakra Petch"` (security/firewall ops), `"Bricolage Grotesque"` (DNS/ops), `"Plus Jakarta Sans"` (dev utilities); uppercase tracked labels (`letter-spacing: 0.06em–0.08em`).

## Motion, Scrollbars & Tactile Polish
- **Transitions**: Fast & snappy (`0.12s–0.18s ease`) on buttons, nav items, and cards; active press `transform: translateY(1px)`.
- **Scrollbars**: Thin dark custom scrollbars (`6px`–`10px`, rounded thumb, subtle hover brighten).
- **Live Feedback**: Pulsing `.dot` indicators for connection health, `2px` focus rings on inputs/textareas.

## Always Do / Never Do
- **Always**:
  - Define semantic CSS custom properties in `:root` (and `[data-theme="light"]` if dual-theme).
  - Match the accent palette & display font to the application's operational domain.
  - Pair dark canvases with subtle grid/dot or radial atmosphere and `JetBrains Mono` for technical values.
- **Never**:
  - Pull in heavy CSS/component frameworks when clean semantic vanilla CSS (`styles.css`) fits better.
  - Use harsh pure `#000000` / `#ffffff` contrast or unstyled browser default scrollbars/inputs.
