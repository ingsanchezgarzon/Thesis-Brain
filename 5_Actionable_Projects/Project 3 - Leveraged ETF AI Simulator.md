---
tags: [project, quant-finance, reinforcement-learning]
proves: "[[Hypothesis - AI-Augmented Investing Simulator]]"
effort: 4-6 weekends
---
# Project 3: Leveraged ETF AI Simulator ("The Decay Lab")

**Goal:** Working slice of [[Architecture - Investing Simulation Lab]] — an educational simulator where an RL agent learns dynamic leverage and must *explain itself*, benchmarked against the hand-derived policy from [[Leveraged ETF Research]]. Perfect Quantified Self-Financier content engine.

## Stack
- Python, **Gymnasium** (custom LETF env), **Stable-Baselines3** (PPO)
- **hmmlearn** (volatility regimes), yfinance (data), Claude API haiku/sonnet (news sentiment scoring + policy explainer)
- vectorbt/empyrical (metrics), Streamlit (public-facing simulator UI)

## Implementation plan
1. **Faithful LETF environment.** Daily reset mechanics, expense ratios, financing costs, spreads — the full [[Volatility Decay]] machinery. *Validation gate: simulate x3 QQQ 2018–2022 and match TQQQ's real path within tolerance before proceeding.*
2. **Regime model.** Fit a 3-state HMM (calm/moderate/extreme) on realized vol; verify states reproduce the 2018–2022 Pareto groups from [[Leveraged ETF Research]].
3. **Scenario generator.** Regime-switching Monte Carlo + block bootstrap → thousands of synthetic paths, plus scripted stress scenarios (2020-style crash, 2022-style grind).
4. **RL agent.** State = (regime posterior, drawdown, realized vol); actions = leverage {0, 1, 1.5, 1.8, 2, 3} via x1/x2/x3 blends; reward = log-wealth − drawdown penalty. Train on synthetic ensembles; evaluate out-of-sample on held-out real history.
5. **Benchmark battery.** Permanent regression tests: buy-hold x1, constant x2, constant x1.8 blend, and the regime-table policy. The agent must beat x1.8 on Calmar/Sharpe or the finding *is* the finding.
6. **Sentiment extension (v2).** Daily LLM-scored news uncertainty index as an extra state feature; measure lead time on regime shifts.
7. **White-box layer.** Policy heatmap (vol × drawdown → leverage), decision-tree distillation, LLM explainer narrating *why* the agent de-levers. Ship the Streamlit "stress-test your guru's claim" mode ([[Cognitive Preservation]]: user predicts before the sim reveals).

## Deliverable & success criteria
Public repo + interactive Streamlit app + YouTube series ("I made an AI learn what took me 4 years of spreadsheets"). Success: env validated against real LETFs; distilled policy readable in one screen; honest out-of-sample comparison published win or lose — the anti-guru ethos is the brand.
