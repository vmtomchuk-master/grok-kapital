# Grok Kapital OS

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Grok](https://img.shields.io/badge/Built%20for-Grok-blue)](https://x.ai/grok)
[![Skills](https://img.shields.io/badge/skills-7-blue)](skills/INDEX.md)
[![Stars](https://img.shields.io/github/stars/vmtomchuk-master/grok-kapital?style=social)](https://github.com/vmtomchuk-master/grok-kapital)

**Autonomous AI Capital Operating System + Ready-to-use Skills Collection**

A multi-agent framework and a set of battle-tested skills that turn capital allocation into a disciplined, evidence-driven process.

Designed for **Grok**. Useful for any solo builder who wants agents that protect capital instead of burning it.

## The Problem

Most AI agent systems optimize for activity, tokens, or content volume.

Kapital OS optimizes for one thing:

> **After-tax capital growth per owner hour and per euro invested.**

## Skills Collection (the most useful part)

All skills are markdown. Copy any folder and use it immediately.

| Skill | What it does |
|-------|--------------|
| **run-cycle** | Full capital cycle: discover → test → decide |
| **opportunity-scorecard** | 14-criteria score (0–70) before you invest time |
| **capital-protection** | Approval gate for any spend |
| **parallel-council** | Scout + Economist + Compliance in parallel → Critic |
| **cheap-test** | Design the smallest real-market signal |
| **provenance** | Force evidence → finding → reason chain |
| **anti-busywork** | Explicit permission to WAIT |

→ Full index: [skills/INDEX.md](skills/INDEX.md)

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

## Quick Start

```bash
git clone https://github.com/vmtomchuk-master/grok-kapital.git
cd grok-kapital
```

1. Open `skills/INDEX.md`
2. Pick a skill and paste its `SKILL.md` into Grok
3. Or start with `GOAL.md` + `skills/run-cycle/SKILL.md`

## What's included

- 7 ready-to-use skills
- 5 agent role definitions
- KPI stages and gates
- Schemas, templates, examples
- Architecture diagram
- Simple Python demo

## Project Structure

```
grok-kapital/
├── skills/                  ← start here
│   ├── INDEX.md
│   ├── run-cycle/
│   ├── opportunity-scorecard/
│   ├── capital-protection/
│   ├── parallel-council/
│   ├── cheap-test/
│   ├── provenance/
│   └── anti-busywork/
├── agents/
├── examples/
├── docs/
└── ...
```

## License

MIT — use, adapt, and build on this freely.

---

**Built for the Grok for Builders program.**
