# Skill: engineering-discipline

Follow a senior-engineer workflow: define → plan → build → verify → ship.

## When to use
- Starting any non-trivial coding or system work
- When an agent tends to jump straight to implementation

## Process
1. **Define** — Write a clear SPEC with acceptance criteria before writing code.
2. **Plan** — Break into small, ordered, checkable tasks.
3. **Build** — Implement one slice at a time.
4. **Verify** — Run tests or explicit checks. Do not claim success without evidence.
5. **Review** — Check for correctness, security, and maintainability.
6. **Ship** — Only when verification passes and the owner approves if required.

## Anti-patterns
- Coding before the SPEC is accepted
- Claiming "it works" without running a check
- Large untested changes

## Exit criteria
- SPEC exists and is accepted
- Each task has a verification step
- Final result passes the acceptance criteria

This skill complements spec-specify, spec-tasks, and checkable-result.
