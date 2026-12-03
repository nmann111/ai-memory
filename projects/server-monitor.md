---
title: ServerMonitor Enterprise NOC
category: projects
tags: [server-monitor, dotnet, noc, sqlite, cobalt-blue, monitoring]
updated: 2026-12-03
---

# ServerMonitor Enterprise

Pure .NET 10 / 11 infrastructure monitoring API, host agent, and NOC console (`d:\automation\server-monitor-live`, `d:\automation\server-monitor`).

## Stack & Architecture
- **Backend & Agent**: `.NET 10 / 11` (`ServerMonitor.Api`, `ServerMonitor.Agent`, `ServerMonitor.Contracts`, `ServerMonitor.Integrations`, `ServerMonitor.Tests`), SQLite persistence, port `5070`, self-contained `win-x64` single-file binary builds.
- **Frontend**: Vanilla HTML/CSS/JS (`wwwroot/index.html`, `wwwroot/styles.css`) with RBAC views (Fleet, Alerts, Events, Policies, Certs, Thresholds, Integrations, Maintenance, Users) and API docs.

## Design Choices
- **Signature Theme (`noc-blue`)**: `#070b14` canvas, `#0b1120` sidebar, `#131d33` cards, `#3b82f6` cobalt primary, `#06b6d4` cyan info, `8px` radius.
- **Layout**: `248px` persistent left `.sidebar` with grouped `.nav-section-label` sections and live count `.badge`s, top filter/action bar, `.kpi-grid`, inline table `.meter` bars, `.drawer` detail panels, `.modal-wide` forms, and `.toast-container`.
