# Loops and Graphs: How to Stop Babysitting Capital Agents

You review every step your agents take. Not because you enjoy it, but because nothing else will catch the mistake before money or time is spent.

Getting out of that chair requires two different mechanisms. Most people build only one.

## A loop makes one unit of work correct without you

A loop is simple: produce, check, correct, repeat until the check passes.

The check is the entire point.

If nothing can fail the work while you are away, you do not have a loop. You have a scheduler that runs optimists.

Write the condition first, and write it so a program or a second agent with fresh context could evaluate it:

- GREEN: the cheap test produced a clear numerical signal
- GREEN: every claim has a quoted source
- GREEN: the Critic returned PASS
- NOT A CHECK: “the research looks good”
- NOT A CHECK: “the model is confident”
- NOT A CHECK: “no errors were raised”

Absence of an error is not evidence of correctness. Build a loop on it and the system will confidently repeat a mistake until the budget is gone.

In Grok Kapital OS this is why we have the **checkable-result** and **parallel-council** skills, and why the Critic always runs with fresh context.

## The ceiling of a loop

A loop makes one unit of work better. That is all it does.

It cannot decide which units should exist, which can run in parallel, or which should never run at all.

You end up with an excellent agent executing the wrong three steps, one after another. Every step is correct. The result is still slow and wrong-shaped.

Tuning the loop will not fix it. The fault is not inside any single unit.

## The graph is the layer above

A graph is the shape of the work: what runs, what runs at the same time, what waits, and where results go back.

A node is one bounded job (Scout, Economist, Compliance, Critic).  
An edge is a real dependency: the next node actually consumes the previous node’s output.

The most common waste is treating “and then” as an edge.  
“Research the market and then check legal constraints” often has no edge. They can run in parallel.

Ask of every arrow: does the next step actually read a concrete output from the previous step?  
If you cannot name the variable that crosses, there is no edge. The wait is pure waste.

This is why **parallel-council** exists: Scout, Economist and Compliance run together, then the Critic synthesizes.

## Where the loop lives

The loop lives *inside* a node.  
The graph lives *between* nodes.

Inside one unit: produce → check → correct → repeat until green.  
Between units: split, fan out, merge, gate, send back.

A graph without loops inside its nodes produces unverified work in parallel — worse than serial, because there is more of it.  
A loop without a graph around it is one very good step in a queue nobody designed.

## Two return paths

A graph without a way back is a pipeline. It produces output and forgets. Next week it starts from the same blind spots.

Working graphs have two return paths:

1. **Correction edge** (short): a gate rejects one unit back to the step that produced it. It fixes the current run.
2. **Learning edge** (long): an accepted result goes back as a constraint that shapes future work. It fixes every run after.

Most systems build the first and skip the second. The tell is a system that is fast and never gets smarter.

In Kapital OS the learning edge is the memory/decisions.md file and the provenance skill. A confirmed finding becomes a constraint for the next cycle.

## Return the unit, not the batch

Four opportunities were researched. One fails the Critic.  
If the whole batch goes back, three correct pieces get rewritten. Their next version is different, not better.

Return only the failed unit, with a clear scope:  
“Fix this finding only. Do not touch the other three.”

Cap it at three attempts. If a unit fails three times, the problem is in the plan that produced it, not in the worker.

## Open the gate on blast radius, not on confidence

Most systems build a confidence score and let anything above a threshold through. Confidence is the weakest input — it is the only one the model can influence.

The strong variable is how expensive the mistake is to undo:

- **Reversible and contained** (a research task, a cheap test design): can run with light checks.
- **Reversible but wide** (a shared assumption that affects several opportunities): needs deterministic checks + Critic.
- **Hard to reverse** (any spend of money, any public action, any legal structure): this lane does not open. It stops at the approval gate, regardless of confidence.

That is exactly what the **capital-protection** skill enforces. Agents have no payment authority. The gate opens only after the owner approves.

## Where to start

1. Take one recurring piece of work (scoring an opportunity, designing a cheap test).
2. Draw the nodes and the real edges.
3. Build the check first — something that can fail loudly.
4. Put the human on one step: the point of highest consequence and lowest reversibility.

Approve the spend.  
Approve the public action.  
Do not review every intermediate research note.

A human in the middle of the graph becomes the slowest node. The graph then runs exactly as fast as a person reading things.

## The three lines that hold it

- Measure the path, not only the final answer.
- A verdict that does not change what runs next is just a report.
- Any failure you do not turn into a permanent constraint, you will meet again.

Most people will keep tuning one loop and calling it a system.  
The ones who draw the graph around it will run a small fleet and never quite understand why everyone else is still babysitting.

---

All the skills referenced here live in the [skills/](../skills/INDEX.md) folder of this repository.  
They are markdown. Paste any of them into Grok and start.
