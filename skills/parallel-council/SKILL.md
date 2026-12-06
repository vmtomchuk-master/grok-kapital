# Skill: parallel-council

Run multiple specialist agents in parallel on the same opportunity, then synthesize.

## When to use
When you have one opportunity and need several expert perspectives before deciding.

## Agents to launch (in parallel)

1. **Scout** — market, demand, channels, competitors
2. **Economist** — unit economics, LTV/CAC, after-tax, kill thresholds
3. **Compliance** — legal, tax, platform risks

## After they return

- Send each result to **Critic** (fresh context, never self-review)
- Orchestrator synthesizes only after Critic PASS
- Produce a single verdict: KILL | TEST | BUILD | SCALE | INSUFFICIENT_DATA

## Output format

```
## Council Summary
- Scout: ...
- Economist: ...
- Compliance: ...

## Critic Notes
...

## Final Verdict
...

## Next Cheapest Test
...
```

## Why this works
Parallel specialists + independent Critic consistently outperforms a single overloaded agent.
