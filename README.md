# Grok Kapital OS

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Grok](https://img.shields.io/badge/Built%20for-Grok-blue)](https://x.ai/grok)
[![Status](https://img.shields.io/badge/status-active-success)]()
[![Stars](https://img.shields.io/github/stars/vmtomchuk-master/grok-kapital?style=social)](https://github.com/vmtomchuk-master/grok-kapital)

**Autonomous AI Capital Operating System**

A multi-agent framework that turns capital allocation into a disciplined, evidence-driven process.

Designed to run on **Grok** (Grok Build + Grok Bot).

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

## Quick Start

1. Clone the repo
   ```bash
   git clone https://github.com/vmtomchuk-master/grok-kapital.git
   cd grok-kapital
   ```
2. Read `GOAL.md` and `agents/`
3. Use the agent definitions with Grok Bot or Grok Build
4. Follow the cycle. Respect the approval gate.

## Project Structure

```
grok-kapital/
├── GOAL.md                 # Strategic goal (owner-controlled)
├── README.md
├── LICENSE
├── agents/
│   ├── orchestrator.md
│   ├── scout.md
│   ├── economist.md
│   ├── compliance.md
│   └── critic.md
├── skills/                  # Reusable skills for Grok
├── board/                   # Task graph, cycles, results
├── memory/                  # Decisions, opportunities, research
└── approvals/               # Owner approval gate
```

## Why Grok?

This framework is built to leverage Grok's strengths:
- Long-running agents (Grok Bot)
- Structured reasoning and tool use (Grok Build)
- Direct collaboration with the builder

## Status

Public Grok-native version of the private Kapital-OS system.  
Active development. Contributions welcome.

## License

MIT — use, adapt, and build on this freely.

---

**Built for the Grok for Builders program.**
