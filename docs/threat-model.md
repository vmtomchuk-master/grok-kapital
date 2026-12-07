# Threat Model — Grok Kapital OS

Practical risks for a system that uses AI agents on capital-related work.

## Assets to protect

- Owner time
- Money / capital allocation decisions
- Decision history and provenance
- Sensitive research or strategy notes
- Integrity of specialist memory

## Main threats

| Threat | Example | Current mitigation | Gap |
|--------|---------|--------------------|-----|
| Prompt injection | Malicious content in a source tricks an agent | three-gates + security-review | Needs stronger source isolation |
| Unauthorized spend | Agent triggers paid action | capital-protection + approval | Relies on owner discipline |
| Context poisoning | Bad data enters specialist memory | Per-specialist memory | No automatic integrity check yet |
| Silent bad decisions | Low-quality output accepted | Independent Critic | Critic can also be wrong |
| Data leakage | Secrets or private notes sent out | security-review checklist | No technical enforcement |
| Log tampering | Past decisions altered | Decision logs | No hash chaining yet |

## Design principles

1. Prefer reversible actions.
2. Require explicit approval for high blast-radius steps.
3. Keep specialists narrow.
4. Log decisions with sources.
5. Add technical controls only when they address a real observed risk.

## Near-term hardening

- Hash-chained decision log (simple integrity)
- Explicit secret handling rules
- Stronger separation of untrusted input
- Security-review as a required gate for external actions

This model is intentionally practical. It focuses on risks that actually appear when agents touch research and capital decisions.
