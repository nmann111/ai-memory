---
title: Copy-Paste CSS Theme Presets
category: design-style
tags: [css, tokens, presets, dark-mode, light-mode, palette]
updated: 2026-12-03
---

# Copy-Paste CSS Theme Presets

Ready-to-use `:root` token blocks extracted from `d:\automation` (including `builds/`).

## 1. Strata Forge (`localhub`, `strata`)
```css
:root {
  --bg: #0b0c10;
  --surface: #12141c;
  --surface-2: #1a1d28;
  --border: rgba(255, 255, 255, 0.11);
  --border-bright: rgba(255, 255, 255, 0.24);
  --text: #f8fafc;
  --muted: #94a3b8;
  --accent: #00f5a0;
  --accent-hover: #34ffb8;
  --coral: #ff5e7e;
  --cobalt: #4f8cff;
  --purple: #b388ff;
}
```
*Backdrop*: `radial-gradient(rgba(255, 255, 255, 0.065) 1px, transparent 1px)` at `24px 24px`, `3px–4px` radius.

## 2. Ops Orange (`pfsense-ai-service`)
```css
:root {
  --bg-canvas: #0b0c10;
  --bg-surface: #12151c;
  --bg-elevated: #181c26;
  --bg-hover: #212735;
  --border: #252b3b;
  --border-bright: #364156;
  --text-primary: #edf1f7;
  --text-secondary: #9aa5b8;
  --text-muted: #67748b;
  --orange: #ff6b2b;
  --emerald: #10b981;
  --amber: #f59e0b;
  --crimson: #f43f5e;
  --sky: #38bdf8;
  --font-display: "Chakra Petch", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}
```

## 3. Ops Cyan (`technitium-ai-service`)
```css
:root {
  --bg-canvas: #090c11;
  --bg-surface: #101620;
  --bg-elevated: #151d2a;
  --bg-hover: #1b2636;
  --border: #1e293b;
  --border-bright: #334155;
  --text-primary: #e6edf5;
  --text-secondary: #94a3b8;
  --text-muted: #64748b;
  --cyan: #22d3ee;
  --emerald: #10b981;
  --amber: #f59e0b;
  --crimson: #f43f5e;
  --font-display: "Bricolage Grotesque", system-ui, sans-serif;
  --font-body: "IBM Plex Sans", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}
```

## 4. Enterprise NOC (`server-monitor-live`)
```css
:root {
  --bg: #070b14;
  --bg-sidebar: #0b1120;
  --bg-elevated: #0f172a;
  --bg-card: #131d33;
  --bg-hover: #1a2744;
  --border: #1e2d4a;
  --border-strong: #2c4068;
  --text: #e2e8f0;
  --text-muted: #8b9bb4;
  --primary: #3b82f6;
  --primary-hover: #2563eb;
  --success: #10b981;
  --warning: #f59e0b;
  --danger: #ef4444;
  --info: #06b6d4;
  --radius: 8px;
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "JetBrains Mono", "Cascadia Code", Consolas, monospace;
}
```

## 5. Studio Glass (`nexusfs`, `it-toolkit`, `web-obsidian`)
```css
:root {
  --bg: #0b0d14;
  --bg-2: #10131c;
  --panel: rgba(22, 26, 38, 0.72);
  --panel-solid: #151926;
  --line: rgba(255, 255, 255, 0.07);
  --line-strong: rgba(255, 255, 255, 0.13);
  --text: #e8eaf2;
  --text-dim: #9aa1b8;
  --text-faint: #646b83;
  --accent: #8b5cf6;
  --accent-2: #22d3ee;
  --ok: #34d399;
  --warn: #fbbf24;
  --danger: #f87171;
  --radius: 12px;
  --font: "Inter", system-ui, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, monospace;
}
```

## 6. Signal Downlink (`video-downloader`)
```css
:root {
  --bg: #07090d;
  --bg-elev: #10151d;
  --ink: #eef2f6;
  --muted: #8b97a8;
  --line: rgba(238, 242, 246, 0.1);
  --signal: #3dffa8;
  --signal-dim: rgba(61, 255, 168, 0.14);
  --warn: #ffb454;
  --danger: #ff6b7a;
  --ok: #3dffa8;
  --radius: 18px;
  --font-display: "Bricolage Grotesque", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
}
```
*Atmosphere*: Fixed subtle SVG fractal-noise `.noise` overlay (`opacity: 0.045`, `pointer-events: none`).

## 7. Zinc Glass (`enginner tool kit`)
```css
:root {
  --bg: #09090b;
  --foreground: #e4e4e7;
  --glass: rgba(24, 24, 27, 0.7);
  --border-subtle: rgba(255, 255, 255, 0.05);
  --accent-blue: #2563eb;
  --accent-emerald: #10b981;
  --scroll-track: #18181b;
  --scroll-thumb: #27272a;
}
```
*Card*: `background: var(--glass); backdrop-filter: blur(12px); border: 1px solid var(--border-subtle);`

## Shared Thin Dark Scrollbar
```css
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: rgba(15, 23, 42, 0.4); }
::-webkit-scrollbar-thumb { background: rgba(100, 116, 139, 0.4); border-radius: 9999px; }
::-webkit-scrollbar-thumb:hover { background: rgba(148, 163, 184, 0.65); }
```
