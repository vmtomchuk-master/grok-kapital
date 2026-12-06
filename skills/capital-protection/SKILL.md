# Skill: capital-protection

Enforce capital protection rules on any proposed action.

## Rules

1. Agents have **no payment authority**.
2. Any action with cost > 0 must produce an approval card:
   - COST
   - HYPOTHESIS
   - CHEAPER ALTERNATIVE
   - EVIDENCE
   - EXPECTED RETURN
   - MAX DOWNSIDE
   - KPI IMPACT
   - STOP-LOSS
3. Evidence before spend: cheap test → real market signal → only then scale.
4. Budget ceilings (adapt to your stages):
   - Stage 0: hard monthly cap
   - Later stages: percentage of profit

## Output
Either:
- APPROVED path with conditions, or
- BLOCKED with reason and cheaper alternative.
