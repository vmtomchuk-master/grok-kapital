# Skill: imac-2017-constraints

Apply tight constraints when running agents on older Macs with ~4 GB GPU VRAM and plenty of system RAM.

## When to use
Whenever the executor model is local and running on hardware similar to a 2017 iMac.

## Mandatory constraints

1. **One unit at a time**  
   Do not ask the model to do multi-step research in a single prompt.

2. **Context limit**  
   Prefer under 6–8k tokens of context. Summarize or drop older material.

3. **Verification outside the model**  
   The local model drafts. Something else checks (rule, script, or stronger model).

4. **Quantized 7B–13B only**  
   Do not attempt larger models for agent loops.

5. **Fail fast**  
   Maximum 2–3 attempts per unit. Then stop and report what is missing.

## Recommended flow

- Local model → draft  
- External check (Critic skill or simple validator)  
- If fail → one correction pass  
- If still fail → escalate or WAIT

## Output

A short note confirming the constraints were applied and what the next checkable unit is.
