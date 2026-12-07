# Security and Cryptography Layer

Kapital OS treats security as part of capital protection, not an afterthought.

## Why it matters

Agents that touch decisions, money, or external systems create new attack surfaces:
- Prompt injection
- Data exfiltration
- Unauthorized actions
- Weak provenance of sources
- Silent modification of memory or logs

A capital system that ignores these risks will eventually lose capital.

## Current protections (already in the OS)

| Mechanism | What it protects |
|-----------|------------------|
| capital-protection skill | Unauthorized or low-value spend |
| three-gates | Source, evidence, and action checks |
| Independent Critic | Output quality and consistency |
| Per-specialist memory | Context pollution and role drift |
| Approval gates | High-consequence actions |
| Decision logs | Auditability |

## Cryptography-related directions

These are areas where cryptography can strengthen the system:

1. **Provenance and integrity**
   - Signed decision logs
   - Hash-chained evidence records
   - Verifiable handoffs between specialists

2. **Access control**
   - Clear separation of what each specialist can read or write
   - Optional encryption of sensitive memory files

3. **External action safety**
   - Require explicit, logged approval before any outbound action
   - Prefer reversible actions where possible

4. **Source verification**
   - Prefer primary sources
   - Record source integrity (URL + timestamp + hash when practical)

## Practical near-term steps

- Add a `security-review` skill that runs before any external or costly action.
- Extend decision logs with simple integrity fields (hash of previous entry).
- Document threat model for typical Kapital OS deployments.
- Keep secrets out of prompts and memory files.

## Longer-term possibilities

- Signed skill packages
- Verifiable computation for critical checks
- Integration with existing crypto tools for key management (only where it adds real value)

Security work should follow the same rule as the rest of the system: add a control when a real risk appears, not for decoration.
