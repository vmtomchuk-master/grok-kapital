# Skill: local-model-agent

Patterns for running reliable agents on weaker hardware or smaller local models.

## Goal
Get useful, verifiable results from models that are not frontier-class.

## Core principles

1. **Narrow the job**  
   One clear, checkable task per call. Avoid open-ended research in one prompt.

2. **Check first, generate second**  
   Define the success condition before the model starts writing.

3. **External verification**  
   Never let the same model grade its own work. Use a second pass, a script, or a stronger model only for the check.

4. **Small context**  
   Keep prompts short. Load only the facts needed for the current step.

5. **Tool over reasoning**  
   If a step can be done with code, a script, or a search — do not ask the model to “think” it.

## Practical patterns

- Split long tasks into 3–5 small units with clear inputs and outputs.
- Use a cheap local model for drafting and a stronger model (or rule) only for verification.
- Prefer structured output (JSON, checklists, tables) over free prose.
- Add a hard stop after N failed attempts on the same unit.

## When this helps

- Running agents on a laptop or single GPU
- Reducing API cost
- Making smaller models finish real tasks more reliably

## Output of this skill

A short plan that lists:
- The smallest checkable units
- Which model (or tool) handles each unit
- How the result will be verified
