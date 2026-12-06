# Layered Harness Notes

Useful patterns adapted for capital allocation agents.

## Four layers that reduce babysitting

1. **Writer / Specialist** (Grok) — does the actual research, scoring, or drafting.
2. **Router / Chief** — assigns work, never executes.
3. **Harness rules** — contracts, gates, handoffs, approval stops.
4. **Verification** — independent Critic with fresh context.

## Practical rules we already enforce

- Agents have no payment authority (capital-protection).
- Every important result goes through an independent Critic.
- Explicit WAIT is valid when value is low.
- Provenance chain on new tasks.
- Owner approves only high-consequence actions.

## What to add next (optional)

- A formal Chief role that only routes.
- Standardized handoff files between specialists.
- Decision logging (what was decided and why).

These patterns help keep the system scalable without the owner reviewing every step.
