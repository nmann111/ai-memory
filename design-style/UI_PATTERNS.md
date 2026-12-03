---
title: Reusable UI Patterns
category: design-style
tags: [ui-patterns, layouts, components, ai-ops, dashboards, navigation]
updated: 2026-12-03
---

# Reusable UI Patterns

Recurring layout shells and UI component blueprints across `d:\automation`.

## 1. App Shell: AI Ops Console (`pfsense-ai-service`, `technitium-ai-service`)
- **Topbar (`.topbar`)**: Brand mark with pulsing dot + `SERVICE // AI OPS` title (`--font-display`) and bulleted subtitle; right-aligned `.status-pill` (`.ok`/`.err`) + quick controls (`.mono-pill`, model/mode selector).
- **Navigation Rail (`.nav-rail`)**: Left vertical rail with numbered/coded items (`.nav-code` in monospace + label) and a pinned `.rail-footer` showing live connection metrics (`.rail-metric`, `.rail-k`, `.rail-v`).
- **Viewport (`.viewport`)**: Tabbed `.tab-panel` views with a clean `.panel-header` (`h1`, subtitle, `.header-actions`).

## 2. App Shell: Floating Glass Dock + Command Palette (`localhub`, `strata`)
- **Sticky Floating Dock (`.floating-dock-wrap` -> `.floating-dock`)**: Centered (`max-width: 1240px`), `rgba(18, 20, 28, 0.92)` + `backdrop-filter: blur(14px)`, rotated diamond `.brand-mark`, compact uppercase `.dock-nav`, and `.cmd-trigger` button showing a `.kbd` shortcut hint.
- **Command Palette (`.cmd-palette-backdrop` -> `.cmd-palette`)**: Blurred modal overlay for keyboard-first navigation across repos, views, and actions.

## 3. App Shell: Enterprise NOC Sidebar (`server-monitor-live`, `it-toolkit`)
- **Grid Shell (`.app-shell`)**: `248px`–`272px` persistent `.sidebar` + `1fr` `.main-area`.
- **Grouped Nav**: Uppercase `.nav-section-label` headings (`Operations`, `Management Layer`), `.nav-item` buttons with live count `.badge` pills, and `.sidebar-footer`.
- **Workspace Overlays**: Top filter/search bar (`.topbar-filters`), slide-over `.drawer`, wide multi-tab modals (`.modal-wide` + `.code-tabs`), and animated `.toast-container` notifications.

## 4. AI Command Center Pattern
- **Starter Prompts (`.quick-chips` -> `.chip`)**: One-click operational prompts above or inside the chat stream.
- **Tool Transparency (`.trace-pill`)**: Inline collapsible/compact badges showing exact MCP/service tool calls and parameters.
- **Safety Approval Cards (`.inline-approval`)**: Inline Approve / Reject cards inside the assistant stream before executing `write` or `destructive` actions.

## 5. Data, Telemetry & Code Display
- **KPI Strip (`.kpi-grid` -> `.kpi-card`)**: High-contrast numeric `.kpi-value` paired with muted uppercase `.kpi-label`.
- **Dense Tables & Meters**: Sortable rows with inline `.meter` progress bars, status `.badge`s, and `.bulk-bar` selection actions.
- **Code & Diffs (`.code-block`)**: `JetBrains Mono` blocks with semantic `.diff-line-add`, `.diff-line-del`, and `.diff-line-hunk` highlighting.
