# Capital Controls for Agents

Patterns drawn from current practice around giving agents access to capital without giving them unrestricted control.

## Core distinction

**Access to capital ≠ unrestricted control.**

An agent may be allowed to research, score, or propose actions. It should not be able to move money or trigger high-consequence actions without explicit limits and approval.

## Practical controls

| Control | Purpose | Implementation idea |
|---------|---------|---------------------|
| Position / spend limits | Cap downside per action or per cycle | Hard numbers in capital-protection skill |
| Approved venues / tools | Limit where the agent can act | Whitelist in specialist contract |
| Idle capital visibility | Surface money or budget that is no longer needed | Periodic review of open allocations |
| Real-time risk adjustment | Tighten limits when conditions change | Owner or Critic can lower thresholds |
| Explicit approval | Human gate for consequential steps | Existing approval templates |
| Audit trail | Make decisions replayable and checkable | Decision log + sources |

## Idle capital

Agents (or budgets assigned to them) can hold resources after the original task is done.

Kapital OS should make it easy to:
- See what is still allocated
- Decide what can be released
- Log the release

## Why this matters

Systems that only focus on “let the agent act” create hidden capital risk.  
Systems that add clear limits, visibility, and approval reduce that risk while still allowing useful autonomy on low-consequence work.

These controls complement the existing capital-protection, three-gates, and security-review skills.
