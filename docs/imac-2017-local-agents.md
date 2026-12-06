# Running Agents on iMac 2017 (approx. 4 GB GPU + 64 GB RAM)

Practical notes for hardware in this class.

## Realistic expectations

| Component | What you have | Implication |
|-----------|---------------|-------------|
| GPU VRAM | ~4 GB | Only very small models fit fully on GPU |
| System RAM | 64 GB | Enough for 7B–13B models on CPU / mixed |
| Age | 2017 | No modern acceleration, slower inference |

You can run useful local agents, but they will be slower and need tighter constraints than cloud models.

## Recommended model sizes

- **Best reliability / speed balance**: 7B–8B quantized (Q4 or Q5)
- **Possible but slower**: 13B quantized on CPU + some GPU offload
- **Avoid for agents**: 30B+ models (too slow for interactive or multi-step work)

## Agent patterns that work on this hardware

1. **Very small tasks**  
   One clear job per call (extract, score, summarize one section).

2. **External check**  
   Let the local model draft. Verify with a simple rule, script, or a stronger model only when needed.

3. **Short context**  
   Keep prompts under 4k–8k tokens when possible.

4. **Hybrid workflow**  
   - Local model for bulk / draft work  
   - Cloud model only for hard verification or final synthesis

5. **Hard stop**  
   After 2–3 failed attempts on the same unit — stop and escalate.

## Suggested tools

- **llama.cpp** or **Ollama** — simplest for macOS
- Quantized GGUF models (Q4_K_M or similar)
- Keep GPU layers low or zero if VRAM is only 4 GB

## Relation to Grok Kapital OS

Use the existing skills with tighter constraints:
- `local-model-agent`
- `checkable-result`
- `karpathy-loops`
- `three-gates`

The capital-protection and approval rules still apply even when the model is local.

## Quick experiment

1. Install Ollama or llama.cpp.
2. Pull a 7B–8B model.
3. Give it one narrow task from the Kapital skills (e.g. score one opportunity with the scorecard).
4. Measure: did it finish? how many corrections? was the output checkable?

This hardware is enough for disciplined, small-step agents. It is not enough for large autonomous swarms without heavy hybrid use.
