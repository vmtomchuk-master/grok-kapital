# Skill: specialist-memory

Keep memory local to each specialist. Do not let every agent see everything.

## Why

Shared long context causes:
- Drift toward the same conclusions
- Higher cost
- Harder debugging

Per-specialist memory keeps roles sharp.

## Rules

1. Each specialist writes only to its own memory area.
2. The Chief may read summaries, not full raw histories.
3. When handing off, include only the facts the next specialist needs.
4. Do not copy entire previous outputs into the next prompt.

## Practical layout

```
memory/
  scout/
  economist/
  compliance/
  critic/
  chief-summaries/
```

## When to use

Whenever more than one specialist is involved in a cycle.

This pattern reduces noise and makes long-running systems more stable.
