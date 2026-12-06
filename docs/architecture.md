# Architecture

## High-level flow

```mermaid
flowchart TD
    GOAL[GOAL.md] --> ORCH[Orchestrator]
    ORCH --> SCOUT[Scout]
    ORCH --> ECON[Economist]
    ORCH --> COMP[Compliance]
    SCOUT --> CRITIC[Critic]
    ECON --> CRITIC
    COMP --> CRITIC
    CRITIC --> MEM[Memory]
    CRITIC --> BOARD[Board / Next Tasks]
    BOARD --> APPROVAL{Cost > 0?}
    APPROVAL -->|Yes| OWNER[Owner Approval]
    APPROVAL -->|No| EXECUTE[Execute]
    OWNER -->|Approved| EXECUTE
    OWNER -->|Rejected| WAIT[WAIT]
    EXECUTE --> MEM
    MEM --> ORCH
```

## Key rules

1. **Orchestrator** never grades its own work.
2. **Critic** always runs with fresh context.
3. Any cost > 0 stops at the approval gate.
4. If no task clears the value gate → the correct outcome is WAIT.
5. All state changes should be traceable (provenance).

## Files that matter

| File / Folder | Purpose |
|---------------|---------|
| `GOAL.md` | Owner-controlled north star |
| `kpi.md` | Stages and gates |
| `agents/` | Role definitions |
| `skills/` | Reusable procedures |
| `board/schema/` | Opportunity and task formats |
| `approvals/` | Capital protection gate |
| `examples/` | Ready-to-use templates |
