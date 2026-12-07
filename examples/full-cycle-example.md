# Full Cycle Example: Opportunity Evaluation

A concrete walkthrough of how Kapital OS handles one opportunity from discovery to decision.

## Input

**Opportunity**: A new open-source tool claims to reduce agent token costs by 40% through better context management.

## Step 1 — Scout (narrow task)

**Task**: Find primary sources and basic facts.  
**Output** (short):
- GitHub repo exists, 1.2k stars, last commit 3 days ago
- README claims 40% reduction
- No independent benchmark found
- License: Apache 2.0

**Handoff**: Summary + links only. Full notes saved to `memory/scout/opp-001.md`.

## Step 2 — Economist

**Task**: Score using opportunity-scorecard.  
**Score**: 41 / 70  
**Key points**:
- High potential value if claim is true
- Evidence is weak (only self-reported)
- Low switching cost

## Step 3 — Security Review

**Action considered**: Spend 4 hours testing the tool.  
**Review**:
- Sources: GitHub + README (primary)
- Data exposure: low (local test)
- Blast radius: 4 hours of time
- Reversible: yes
- Recommendation: proceed with time box

## Step 4 — Critic (fresh context)

Receives only the score + summary.  
**Verdict**: Score is reasonable, but evidence is insufficient for any paid adoption. Recommend cheap test only.

## Step 5 — Owner Decision

**Decision**: Run a 2-hour cheap test. Do not adopt yet.  
**Logged** in decision log with sources and critic note.

## Outcome

- No money spent
- Time bounded
- Clear record of why the decision was made
- Next action is defined and small

This is the pattern the system enforces: evidence before commitment, independent check, and explicit owner approval for anything non-trivial.
