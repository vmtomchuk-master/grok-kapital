# Architectural Patterns (adapted from Orbital and harness engineering)

Patterns extracted and adapted for Grok Kapital OS.

## Core topology

One Chief that routes. Specialists that execute. Human that approves high-consequence actions.

```
[ Owner ]
    |
  approve (only for money, public actions, irreversible steps)
    |
[ Chief / Orchestrator ]
    |
┌───────────────────────────────┐
Scout   Economist   Compliance   Critic
    |        |          |          |
 memory   memory     memory     memory
```

## Key rules

1. **Chief routes, never executes**  
   It assigns work and collects results. It does not research or score.

2. **Specialists see only what they need**  
   No specialist has the full picture. This reduces drift and context pollution.

3. **Memory is per-specialist**  
   Each role keeps its own memory. The Chief does not hold all history.

4. **Approval is the only way out for high-consequence actions**  
   Nothing that spends money, publishes, or is hard to reverse leaves without owner approval.

5. **Graph, not chain**  
   Independent specialists can run in parallel. Only real dependencies create edges.

## Mapping to Grok Kapital OS

| Orbital concept | Kapital OS equivalent |
|-----------------|-----------------------|
| CHIEF | Orchestrator / chief-router skill |
| Decks (specialists) | Scout, Economist, Compliance, Critic |
| Approve | capital-protection + approval templates |
| Per-deck memory | Role-specific memory files |
| Floor plan | Architecture diagram in docs/ |

## Useful additions from the pattern

- Explicit separation: inbound vs outbound roles (if needed later).
- Park-for-review state before approval.
- One owner, one approval surface.

These patterns strengthen the existing multi-agent design without adding unnecessary complexity.
