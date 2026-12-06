# Skill: run-cycle

Execute one full Kapital OS cycle.

## When to use
Whenever you want to advance the system: daily, after new data, or on a schedule with Grok Bot.

## Steps

1. **Read state**
   - GOAL.md
   - kpi.md
   - Last cycle (if any)
   - memory/decisions.md
   - Current board

2. **Value gate**
   - Is there a task with high expected value relative to cost and owner time?
   - If no → outcome = **WAIT**. Stop. Explain what data would unlock value.

3. **Execute (if yes)**
   - Launch Scout / Economist / Compliance in parallel where possible
   - Collect results
   - Send each result to Critic (fresh context)
   - Only mark done after Critic PASS

4. **Learn**
   - Write findings into memory/
   - Update opportunity files
   - Log decisions

5. **Generate next work**
   - Create new tasks only if they follow from evidence
   - Include provenance (evidence quote → finding → reason)
   - If cost > 0 → create approval card instead of executing

6. **Close the cycle**
   Answer these 6 questions in the cycle log:
   1. What did we learn?
   2. What changed?
   3. Highest-value next action?
   4. New tasks needed?
   5. Can they run without owner?
   6. Decision: EXECUTE / REQUEST APPROVAL / WAIT

## Anti-busywork rule
If nothing clears the value gate — **WAIT**.  
Do not invent work to look productive.
