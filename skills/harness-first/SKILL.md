# Skill: harness-first

Focus on the harness (loops, memory, verification, gates) rather than chasing the latest model.

## Core insight
Most agent failures come from a weak harness, not a weak model.

## Checklist before scaling agent use

- [ ] Clear cycle with defined start and end
- [ ] Independent verification step (Critic)
- [ ] Memory that survives across cycles
- [ ] Approval gate for any cost or external action
- [ ] Explicit WAIT when value is low
- [ ] Provenance on new tasks

## When the model changes
A good harness continues to work.  
A weak harness breaks with every new model.

## Output
List which harness elements are missing for the current opportunity and the smallest fix for each.
