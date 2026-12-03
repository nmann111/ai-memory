---
title: Vanilla CSS with Semantic Design Tokens over Heavy UI Frameworks
category: decisions
tags: [decision, css, design-tokens, frontend]
updated: 2026-12-03
---

# Decision: Vanilla CSS + Semantic `:root` Tokens

## Context
Across `localhub`, `pfsense-ai-service`, `technitium-ai-service`, `server-monitor-live`, `it-toolkit`, `nexusfs`, and `workflow-engine`, UIs need distinct operational personalities, fast load times, and often zero external build/runtime dependencies.

## Decision
Use clean, self-contained stylesheets (`styles.css`) anchored by `:root` CSS custom properties for surfaces, borders, text hierarchy, domain accents, semantics, and typography—paired with Google Fonts (`Inter` / `IBM Plex Sans` + `JetBrains Mono` + optional display font) and `lucide-react` when using React.

## Alternatives Considered
- Adopting heavy component libraries (MUI, Ant Design, Chakra) — adds bundle weight, locks apps into generic styling, and breaks zero-dependency standalone targets like `strata-desktop` / `strata-server`.

## Consequences
- Every project keeps a distinct, cohesive dark-ops identity while sharing predictable token names and layout primitives (`UI_PATTERNS.md`).
