---
title: ENG-KIT (IT & Cloud Architecture Toolkit)
category: projects
tags: [engineer-toolkit, eng-kit, nextjs, tailwind, glassmorphism, architecture, toolkit]
updated: 2026-12-03
---

# ENG-KIT — IT & Cloud Architecture Toolkit

Multi-module IT & Cloud architecture workbench (`d:\automation\builds\enginner tool kit`) built in two editions: a full-stack Next.js app (`engineer-toolkit/`) and a standalone zero-build HTML/CSS/JS version (`eng-kit-pure-html/`).

## Stack & Modules
- **Next.js Edition (`engineer-toolkit/`)**: Next.js 16, React 19, TypeScript, Tailwind CSS v4, `framer-motion`, `lucide-react`, `next-auth`, `bcryptjs`, `zod`, and `@playwright/test` E2E tests.
- **Pure HTML Edition (`eng-kit-pure-html/`)**: Zero-build HTML + Tailwind CDN + custom `assets/css/styles.css` glassmorphism layer.
- **Core Modules**: Dashboard Overview, Access Control, Architecture Designer, Capacity Planner, Diagram Designer, Network Calculator, Report Generator, Scripts & Docs, Security Spec, and Vault.

## Design Choices
- **Signature Theme (`zinc-glass`)**: `#09090b` zinc obsidian canvas, `.glass-card` (`rgba(24, 24, 27, 0.7)` + `backdrop-filter: blur(12px)`), subtle `rgba(255, 255, 255, 0.05)` hairlines, and blue-to-emerald (`#2563eb` / `#10b981`) active accents with `Inter` / `Geist` typography.
