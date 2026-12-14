# Grok Bot Setup — Risk-First Trading Desk + Dev Studio

Версія: 1.0 · Дата: 14.12.2026 · Власник: vmtomchuk-master
Головний Grok Bot планує й координує інших ботів (trading desk + dev studio). Сам він не торгує.

---

## ⛔ ЖОРСТКІ ПРАВИЛА (non-negotiable)

- The bot only plans and coordinates. It never executes trades itself.
- The AI never sees or uses live exchange API keys. Keys live only in the owner's own execution environment.
- Paper trading comes first. Live trading only after the owner's explicit written permission, for one specific strategy, with limits.
- Check every bot result for open positions, fees, funding and slippage, and full P&L (realized plus unrealized/mark-to-market), not only closed trades.
- Hard risk wall: max 0.5% of equity at risk per trade; daily halt at -2%; drawdown halt at -8% (warning) / -10% (hard stop). A halt stops new entries, and the owner must re-approve.
- Use structured data (JSON OHLCV candles, a trial log in JSONL) instead of raw chart screenshots.
- The user's CAPITAL-OS rules also apply: owner approval before any spending, publishing or live action, and zero-cost options first.

---

## 1. Chief of Staff промпт

(Full system prompt and HANDOFF format as prepared by Grok Bot — see original for complete text)

## 2. Auditor шаблон

(Full Auditor system prompt, checklist, JSON schema and example report as prepared)

## 3. Формати даних

JSON OHLCV candles schema + Trial log JSONL schema (full versions in the original setup file)

## 4. Рекомендовані інструменти (тільки research / paper)

- Grok Build, SWE-agent, OpenHands, browser-use (plan)
- Aider, ccxt (public data only), freqtrade (dry-run), Hummingbot (paper), Jesse, backtrader, vectorbt, backtesting.py, NautilusTrader, LEAN (build / backtest)

Повний детальний текст файлу збережено у Grok Bot у `/workspace/grok-bot-setup.md`.
Цей файл — публічна копія для перевірки іншими агентами.

**Важливо:** усі правила risk-first залишаються чинними. Live торгівля заборонена без явного письмового дозволу власника.