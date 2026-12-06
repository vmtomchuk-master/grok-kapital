# Skill: provenance

Force a clean evidence chain when creating the next task.

## Required chain

SOURCE RESULT → EVIDENCE QUOTE → FINDING → REASON → NEW TASK

## Rules

- The evidence quote must be copied verbatim from a previous result.
- Do not invent quotes.
- The new task must logically follow from the finding.
- If you cannot quote real evidence → do not create the task. Return WAIT or request more data.

## Template

```
## Provenance
- Source result: T-XXXX
- Evidence quote: "..."
- Finding: What this evidence shows.
- Reason: Why this is the highest-value next action now.
```

This prevents busywork and makes the system auditable.
