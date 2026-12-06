# Harness Building Blocks for Capital Agents

Distilled and adapted patterns from harness engineering practice (including large field guides like the 600-block collections).

The core equation:

**Agent = Model + Harness**

The model is the intelligence. The harness is everything that makes it reliable, constrained, and useful over time.

## Essential building blocks

### 1. Guides (feed-forward)
Things that shape behavior *before* the model acts.

- Role contracts (JOB / SOURCES / FORBIDDEN)
- GOAL.md and kpi.md
- Explicit skills
- Approval rules
- Narrow task definitions

### 2. Sensors (feed-back)
Things that check work *after* the model acts.

- Independent Critic (fresh context)
- Checkable results
- Provenance chain
- Decision logs
- Owner approval gate

### 3. Loop control
- Produce → check → correct → repeat until green
- Hard stop after N failures
- Explicit WAIT when value is low

### 4. Graph control
- Chief routes, specialists execute
- Parallel where there is no real dependency
- Per-specialist memory
- Clean handoffs

### 5. Memory and state
- Durable files instead of long chat
- Role-specific memory
- Learning edge: accepted results become constraints for future cycles

### 6. Safety and cost
- No payment authority for agents
- Three gates (source / evidence / action)
- Blast-radius thinking (reversible vs hard to reverse)
- Owner time budget

## Minimal viable harness for Kapital OS

1. GOAL.md + kpi.md
2. capital-protection skill
3. Independent Critic
4. checkable-result
5. handoff format
6. Approval template
7. Weekly review

Add more only when a real failure shows the need.

## How to strengthen the harness

When something goes wrong, prefer fixing the harness over changing the model:

- Missing check? Add a sensor.
- Agent oversteps? Tighten the guide or gate.
- Context pollution? Narrow the specialist or memory.
- Busywork? Strengthen the anti-busywork / WAIT rule.

The model is a commodity. The harness is the durable advantage.
