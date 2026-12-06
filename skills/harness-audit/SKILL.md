# Skill: harness-audit

Review the current harness and identify the highest-leverage improvement.

## When to use
Once per week, or after a noticeable failure.

## Questions to answer

1. What failed or felt fragile last cycle?
2. Was the problem in the model or in the surrounding system?
3. Which guide (instruction, constraint, skill) was missing or weak?
4. Which sensor (check, Critic, log) failed to catch it?
5. What is the single smallest change that would prevent this class of failure?

## Output

```
## Harness Audit
- Observed issue: 
- Root cause (model vs harness): 
- Weak guide: 
- Weak sensor: 
- Recommended change: 
- Priority: high / medium / low
```

Prefer small, concrete harness improvements over large rewrites.
