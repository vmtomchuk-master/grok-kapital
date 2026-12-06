# Grok Kapital OS

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Grok](https://img.shields.io/badge/Built%20for-Grok-blue)](https://x.ai/grok)
[![Status](https://img.shields.io/badge/status-active-success)]()
[![Stars](https://img.shields.io/github/stars/vmtomchuk-master/grok-kapital?style=social)](https://github.com/vmtomchuk-master/grok-kapital)

**Autonomous AI Capital Operating System**

A multi-agent framework that turns capital allocation into a disciplined, evidence-driven process.

Designed to run on **Grok** (Grok Build + Grok Bot).  
Useful for any solo builder, founder, or capital allocator who wants AI agents that protect capital instead of burning it.

## The Problem

Most AI agent systems optimize for activity, tokens, or content volume.

Kapital OS optimizes for one thing:

> **After-tax capital growth per owner hour and per euro invested.**

## The Cycle

```
DISCOVER → RESEARCH → HYPOTHESIS → CHEAP REAL-MARKET TEST
         → DATA → KILL / IMPROVE / BUILD / SCALE
         → PROFIT → REINVEST → AUTOMATE → COMPOUND
```

## Core Principles

| Principle | Meaning |
|-----------|---------|
| **Evidence before spend** | No capital deployed without a cheap test and real market signal |
| **Capital protection** | Agents cannot spend money. Every cost requires owner approval |
| **Independent Critic** | No agent grades its own work. FAIL is a valid result |
| **Anti-busywork** | If nothing high-value exists — WAIT. Do not invent work |
| **Owner time budget** | 4–5 hours/week. Everything else is automated |

## Agent Roles

| Role | Responsibility |
|------|----------------|
| **Orchestrator** | Decomposes goals, prioritizes, synthesizes, creates next tasks |
| **Scout** | Market, competitors, channels, demand |
| **Economist** | Unit economics, LTV/CAC, after-tax view, kill thresholds |
| **Compliance** | Legal, tax, platform rules, regulatory constraints |
| **Critic** | Independent verification with fresh context |

## What's included

- Ready-to-use agent role definitions
- Skills: `run-cycle`, `opportunity-scorecard`, `capital-protection`
- KPI stages and gates (`kpi.md`)
- Schemas for opportunities and tasks
- Example opportunity file
- Simple Python demo of verdict logic

## Quick Start with Grok

1. Clone the repo
   ```bash
   git clone https://github.com/vmtomchuk-master/grok-kapital.git
   cd grok-kapital
   ```
2. Open Grok (or Grok Bot)
3. Paste the content of any file from `agents/` or `skills/` as a system prompt or skill
4. Start with `GOAL.md` + `skills/run-cycle/SKILL.md`
5. Use `examples/OPP-EXAMPLE.md` as a template for your first opportunity

## Project Structure

```
grok-kapital/
├── GOAL.md
├── kpi.md
├── README.md
├── agents/
├── skills/
│   ├── run-cycle/
│   ├── opportunity-scorecard/
│   └── capital-protection/
├── board/schema/
├── examples/
├── demo/
└── ...
```

## Why Grok?

This framework is built to leverage Grok's strengths:
- Long-running agents (Grok Bot)
- Structured reasoning and tool use (Grok Build)
- Direct collaboration with the builder

## Status

Public, generalized version of a private capital operating system.  
Active development. Contributions welcome.

## License

MIT — use, adapt, and build on this freely.

---

**Built for the Grok for Builders program.**
