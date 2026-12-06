# Skill: handoff

Standardize how one agent passes work to the next.

## When to use
At the end of every specialist task before the result goes to the Critic or Chief.

## Required handoff format

```
TASK: What was asked
STATUS: complete / partial / blocked
OUTPUT: Path or summary of the deliverable
SOURCES: Links, quotes, files used
NEXT OWNER: Who should receive this
DECISIONS: What was chosen and why
UNCERTAINTIES: What remains unclear
DO-NOT-ASSUME: What the next agent must re-verify
```

## Rules

- No handoff file = task is not done.
- The next agent must not assume anything marked DO-NOT-ASSUME.
- Uncertainties must be explicit.

This keeps context clean and prevents silent error propagation.
