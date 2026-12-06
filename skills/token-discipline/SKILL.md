# Skill: token-discipline

Apply strict token discipline to every handoff and specialist call.

## Rules

1. Never paste a full previous output if a summary is enough.
2. Include only the facts the next specialist needs.
3. Prefer file references over inline content when possible.
4. Keep specialist prompts under 8k tokens whenever practical.
5. Give the Critic a fresh context + the result only.
6. After approval, write the full result to a file and pass only a short summary forward.

## Handoff template (preferred)

```
## Handoff
- Result: (one paragraph)
- Sources: (links or file paths)
- Open questions: (if any)
- Next action needed: 
- Full details: see [file path]
```

## When to escalate

If a task requires more than ~8k tokens of context to be reliable, split it into smaller units instead of expanding the prompt.

This skill is especially important for long-running cycles and weaker hardware.
