# Agents on Weaker Hardware — Research Notes

Ideas and patterns for making agent systems work better when the model is small, local, or resource-constrained.

## Why smaller models fail at agent work

- They lose the plot in long contexts
- They are optimistic and rarely self-correct
- They struggle with multi-step planning
- They hallucinate tool results or skip checks

## What actually helps

| Technique | Why it works | Difficulty |
|-----------|--------------|------------|
| Very narrow tasks | Less room to drift | Low |
| External verification | Model does not grade itself | Low |
| Structured output | Easier to check programmatically | Low |
| Explicit stop conditions | Prevents endless loops | Low |
| Separate planner vs executor | Planner can be stronger or slower | Medium |
| Cache and reuse intermediate results | Reduces repeated work | Medium |
| Hybrid local + API | Use local for bulk, API for hard steps | Medium |

## Simple experiment ideas

1. Take one recurring task (summarize a page, extract numbers, score an opportunity).
2. Run it with a small local model and a frontier model.
3. Measure:
   - Did it finish?
   - How many corrections were needed?
   - Was the final result checkable?
4. Add one constraint (external check, smaller context, structured output) and measure again.

## Relation to Grok Kapital OS

Many of the existing skills already help here:
- `checkable-result`
- `karpathy-loops`
- `three-gates`
- `handoff`

The local-model-agent skill adds hardware-aware constraints on top of them.

## Open questions worth testing

- How small can the executor model be if the Critic is stronger?
- Does forcing JSON output improve reliability more than longer prompts?
- At what point does a hybrid (local draft + API verify) beat pure local or pure API on cost per correct result?
