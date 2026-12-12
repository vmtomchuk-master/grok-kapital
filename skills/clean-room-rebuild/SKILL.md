# Skill: clean-room-rebuild

Rebuild a feature or system from observed behavior and evidence only. Never copy source you do not own.

## When to use
- You want to understand or recreate a useful feature without its source
- You need a verifiable SPEC.md before implementation
- You are working with black-box tools, APIs, or apps

## Core loop
1. Observe behavior and collect evidence (logs, network, UI, outputs).
2. Write a SPEC.md that describes what the feature must do.
3. List acceptance criteria that can be checked.
4. Implement a clean-room version.
5. Verify against the original behavior and the SPEC.
6. If it fails, update the SPEC with new evidence and repeat.

## Rules
- Label every claim: OBSERVED / INFERRED / HYPOTHESIS.
- Never present an inference as a verified fact.
- Keep the original and the rebuild separate.
- Stop and ask the owner if legal or ethical boundaries are unclear.

## Output
```
## SPEC.md
- Observed behavior:
- Acceptance criteria:
- Out of scope:
- Evidence sources:
- Open questions:
```

This skill complements spec-specify, evidence-first, and verification patterns.
