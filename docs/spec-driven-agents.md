# Spec-Driven Development for Agents

Adapted from the ideas in GitHub Spec Kit for capital-focused and multi-agent systems.

## Why it matters

Most agent failures happen because work starts before intent is clear. Spec-driven steps force clarification and planning before action, which reduces wasted capital and broken outputs.

## Core flow (adapted)

1. **Constitution** — hard rules and limits
2. **Specify** — what success looks like
3. **Clarify** — ask what is missing
4. **Plan** — minimal approach and risks
5. **Tasks** — ordered, checkable units
6. **Implement** — only after the above are accepted
7. **Converge / Review** — check against the specification

## Integration with Kapital OS

These skills sit in front of existing capital-protection, three-gates, and Critic patterns.

- Use `spec-*` skills before any significant spend or external action.
- The Critic can review the specification and plan on a fresh context.
- Decision logs should reference the accepted specification.

## Transfer to other agents

Any agent that can read markdown can use these skills:

1. Copy the desired `skills/spec-*/SKILL.md` files.
2. Paste the content as a system prompt or skill.
3. Instruct the agent: "Follow the spec-driven flow before implementing."

This works with Grok, Claude, Cursor, local models, and custom harnesses.

## Safety notes

- Never approve a specification you have not read.
- Keep capital limits in the constitution.
- Prefer reversible first steps.

Link to original Spec Kit: https://github.com/github/spec-kit
