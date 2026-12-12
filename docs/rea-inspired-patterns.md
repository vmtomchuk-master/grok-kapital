# REA-Inspired Patterns for Agents

Extracted from the REA ecosystem (morluto/rea and related lists) and adapted for safe agent use.

## Useful core idea
**Binary / black box → evidence → SPEC.md → clean-room rebuild → verify → iterate.**

This matches our existing Spec-Driven and Evidence-First approach.

## Key public resources (as of Dec 2026)
- REA itself: https://github.com/morluto/rea (MCP server that connects agents to existing RE tools)
- Awesome AI Reverse Engineering: https://github.com/zhuyansen/awesome-ai-reverse-engineering
- Awesome Reverse Engineering (by REA author): https://github.com/morluto/awesome-reverse-engineering

## What is practical for Kapital OS
1. **Clean-room SPEC.md loop** — already added as skill `clean-room-rebuild`.
2. **Evidence labeling** — reinforce OBSERVED / INFERRED / HYPOTHESIS.
3. **Independent verification** — never accept an agent’s reconstruction claim without re-checking the behavior.
4. **Tool boundaries** — agents may inspect only what the owner has authorized.

## What we deliberately do not copy
- Full reverse-engineering toolchains (Ghidra, Frida, etc.) — out of scope and high risk.
- Any workflow that could be used for unauthorized access or IP violation.

## Recommended next step
Use the `clean-room-rebuild` skill when an agent needs to understand or recreate a useful external feature inside an authorized project.

Source inspiration: post by @0xluffy_eth and the REA project.
