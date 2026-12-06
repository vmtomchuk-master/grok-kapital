# Token Efficiency in Kapital OS

Practical rules that reduce token spend without losing quality.

## Core principles

1. **Narrow context beats long history**  
   Each specialist sees only what it needs for the current unit of work.

2. **Files over chat**  
   Durable state lives in files. Do not re-paste full previous outputs into the next prompt.

3. **Summaries, not raw dumps**  
   Handoffs contain facts, sources, and decisions — not entire research logs.

4. **One job per call**  
   Avoid multi-step prompts when the model is local or the task is complex.

5. **Fresh context for the Critic**  
   The Critic should not inherit the producer’s full history.

## Practical limits

| Component | Recommended limit | Why |
|-----------|-------------------|-----|
| Specialist prompt | 4k–8k tokens | Keeps focus and speed |
| Handoff size | 300–800 tokens | Enough for facts, not noise |
| Critic context | Fresh + result only | Independent verification |
| Full history | Never in prompt | Use files + short summary |

## High-impact practices

- Use the `handoff` skill strictly.
- Apply `specialist-memory` (each role keeps its own memory).
- Prefer `chief-router` to avoid every agent seeing everything.
- Run independent Critic on a clean context.
- Stop after 2–3 failed attempts on the same unit.
- Use explicit WAIT when the next step has low expected value.

## What burns tokens fastest

- Pasting entire previous outputs into the next prompt
- Letting all specialists see the full conversation
- Long exploratory prompts without a clear deliverable
- Retrying the same task without changing constraints
- Carrying unused memory across cycles

## Minimal efficient loop

1. Chief assigns a narrow task with only the needed facts.
2. Specialist produces a short, checkable result.
3. Handoff contains only: result + sources + next needed action.
4. Critic reviews on a fresh context.
5. Approved result is written to file. Only the summary goes forward.

These rules compound. The longer the system runs, the bigger the difference between disciplined and undisciplined context management.
