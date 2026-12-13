# Risk-First Trading Bot Design

## Reality Check
There is no truly loss-proof ("безпрограшний") trading bot. Markets can move against any strategy. The goal is to minimize the probability and size of losses while seeking small, consistent edges.

## Closest Approaches to Low-Risk
1. **Pure arbitrage** (cross-exchange or prediction markets) — smallest edge, highest competition, still has execution risk.
2. **Funding rate / delta-neutral** harvesting — can produce small positive expected value with temporary drawdowns.
3. **Strict risk-limited directional** — normal strategies behind hard risk walls.

## Core Principles (non-negotiable)
- AI proposes, code decides and executes.
- AI never sees or holds exchange API keys.
- Paper trading first for a statistically meaningful period.
- Every idea (including failures) is logged in a trial log.
- Hard risk wall that cannot be overridden by the model.

## Risk Wall Rules
- Maximum risk per trade: 0.5% of equity.
- Daily loss halt: 2% of equity.
- Maximum drawdown halt: 8–10% (then require manual restart).
- Position sizing is deterministic (volatility targeting or fixed fractional).
- No leverage above 2–3x without explicit owner approval and paper proof.
- Kill switch accessible at any time.

## Architecture (7-agent style, adapted)
1. **Chief of Staff** — only agent that talks to the owner. Daily brief + kill command.
2. **Market Scout** — regime detection only. Never recommends trades.
3. **Strategy Researcher** — overnight idea generation + backtest with realistic costs.
4. **Validator** — re-tests survivors on unseen data at higher costs. Can only reject.
5. **Portfolio Manager** — correlation check, keeps best uncorrelated ideas.
6. **Risk Officer** — final veto. Owns the risk wall. Cannot be overridden.
7. **Execution Trader** — places only what Risk Officer approved. Logs fills, fees, slippage.

## Recommended First Implementation Path
1. Paper trading desk with the above risk wall.
2. Focus on funding-rate arbitrage or simple mean-reversion with tight stops as the first strategy family.
3. Full trial log + independent verifier agent.
4. Only after months of positive paper results consider tiny live capital.

## Tools / Libraries to Consider
- Hummingbot (market making & arbitrage)
- freqtrade (with strict risk plugins)
- ccxt (data + paper execution)
- vectorbt or custom backtester with cost modeling

## Owner Controls
- All live capital changes require explicit approval.
- Risk parameters are locked after initial setup.
- Weekly audit of trial log and risk events.

This design prioritizes survival over returns. Survival first, edge second.