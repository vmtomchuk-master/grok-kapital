# Skills Index

All skills in one place. Copy any folder into your Grok / Claude / Cursor skills directory.

| Skill | When to use | Value |
|-------|-------------|-------|
| [run-cycle](run-cycle/) | Start or continue a capital cycle | Full loop: discover → test → decide |
| [opportunity-scorecard](opportunity-scorecard/) | Score a new idea before spending time | 14-criteria 0–70 score |
| [capital-protection](capital-protection/) | Any action that costs money | Approval gate + downside limits |
| [parallel-council](parallel-council/) | Need multiple expert views | Scout + Economist + Compliance → Critic |
| [cheap-test](cheap-test/) | Design the smallest real-market signal | Evidence before spend |
| [provenance](provenance/) | Create next task from results | Evidence → finding → reason chain |
| [anti-busywork](anti-busywork/) | Feeling the urge to "do something" | Explicit WAIT permission |
| [karpathy-loops](karpathy-loops/) | Before significant agent work | Think → Simple → Surgical → Verify |
| [harness-first](harness-first/) | System feels fragile | Strengthen loops, memory, gates |
| [checkable-result](checkable-result/) | Any task definition | Make outputs verifiable |
| [weekly-review](weekly-review/) | Once per week | Stay aligned with capital goals |
| [kill-decision](kill-decision/) | Evidence says stop | Documented early kill |
| [owner-brief](owner-brief/) | End of cycle or approval | Short high-signal update |
| [chief-router](chief-router/) | Multiple specialists | Routes work, never executes |
| [handoff](handoff/) | Passing work between agents | Clean, auditable handovers |
| [three-gates](three-gates/) | Before external or costly actions | Source + Evidence + Action gates |
| [decision-log](decision-log/) | After important choices | Structured, auditable decisions |
| [local-model-agent](local-model-agent/) | Weaker hardware or small models | Reliable agents on limited resources |
| [imac-2017-constraints](imac-2017-constraints/) | Older Macs ~4 GB GPU | Tight constraints for local agents |
| [specialist-memory](specialist-memory/) | Multiple specialists | Keep memory local to each role |
| [harness-audit](harness-audit/) | After failures or weekly | Find the highest-leverage harness fix |
| [token-discipline](token-discipline/) | Every handoff and specialist call | Reduce token spend without losing quality |
| [security-review](security-review/) | Before external or costly actions | Check sources, exposure, and blast radius |
| [idle-capital-review](idle-capital-review/) | Weekly or after cycles | Find and release unused capital |
| [spec-constitution](spec-constitution/) | Start of a project or cycle | Hard rules and capital limits |
| [spec-specify](spec-specify/) | Before significant work | Clear acceptance criteria |
| [spec-clarify](spec-clarify/) | When ambiguity exists | Ask only high-leverage questions |
| [spec-plan](spec-plan/) | After specification is accepted | Minimal approach + risks |
| [spec-tasks](spec-tasks/) | After plan is accepted | Ordered, checkable tasks |
| [clean-room-rebuild](clean-room-rebuild/) | Understand or recreate a black-box feature | Evidence → SPEC.md → verify loop |
| [risk-first-trading](../docs/risk-first-trading-bot.md) | Designing low-risk trading systems | Survival-first bot architecture with hard risk walls |

## Sources of inspiration

- Andrej Karpathy (harness, loops, verification, simplicity)
- Andrew Ng (directing workflow, reviewing work)
- Real multi-agent practice (parallel councils, independent critics)
- Capital allocation discipline (evidence before spend)
- Layered harness patterns (chief that routes, formal handoffs, three gates)
- Orbital-style architecture (Chief + specialists + per-role memory + approval)
- Harness engineering building blocks (guides, sensors, loops, graphs)
- Security and integrity considerations for agent systems
- Capital control patterns (access ≠ unrestricted control, idle capital visibility)
- Spec-Driven Development (GitHub Spec Kit patterns)
- REA-style clean-room evidence loops
- Local / small-model agent reliability patterns

## How to use with Grok

1. Pick a skill
2. Paste `SKILL.md` content as a system prompt or skill
3. Or tell Grok: "Use the run-cycle skill"

See also [docs/spec-driven-agents.md](../docs/spec-driven-agents.md) and [docs/rea-inspired-patterns.md](../docs/rea-inspired-patterns.md).
