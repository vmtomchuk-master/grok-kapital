# Task schema

```
id: T-NNNN
title: short imperative
type: research | economics | compliance | synthesis | test-design | build | owner_decision
role: orchestrator | scout | economist | compliance | critic
status: pending → in_progress → review → done | needs_owner | cancelled
priority: 0..1 (expected value vs cost & owner time)
cost_eur: cash cost; > 0 ⇒ needs owner approval
opportunity: OPP-xxx
depends_on: [T-...]
```

## Body sections
- ## Goal
- ## Definition of done
- ## Provenance (Evidence quote / Finding / Reason)

## Rules
- Tasks with cost > 0 must go through approval
- No duplicates
- Must clear the value gate
