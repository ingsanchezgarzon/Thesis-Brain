---
tags: [hypothesis, quant-finance, reinforcement-learning, llm]
status: core-thesis
---
# Hypothesis: The AI-Augmented Leveraged-ETF Simulator

**Claim:** My [[Leveraged ETF Research]] found that optimal leverage is **regime-dependent** (calm→x3, moderate→x2, extreme→x1, long-run ≈x1.8). That table is a hand-derived *policy*. Modern AI can learn, stress-test, and explain a superior dynamic policy — while keeping the quantitative-auditing, anti-guru ethos: the simulator is a **truth machine for strategies**, not a trading bot promising alpha.

## Three modernization layers

### 1. Regime detection (the missing state variable)
Replace static Pareto groupings of Nasdaq daily changes with a live regime model: Hidden Markov Models / Gaussian mixtures on realized volatility + VIX term structure, augmented by **LLM sentiment features** (FinBERT or Claude scoring news/Fed statements/earnings-call tone into a daily fear/uncertainty index). Hypothesis: sentiment leads realized-volatility regime shifts by days — exactly the window where [[Volatility Decay]] decisions matter.

### 2. Dynamic leverage policy via deep RL
Formulate as MDP: state = (regime posterior, drawdown, realized vol, sentiment index); actions = leverage in {0, 1, 1.5, 1.8, 2, 3} via x1/x2 blending; reward = log-wealth with drawdown penalty (matching my "recovery time" concern). Train PPO/SAC on **synthetic paths** from a calibrated regime-switching Monte Carlo (bootstrapped from 2018–2022 data plus stress scenarios), not just one historical path — avoiding backtest overfitting. Benchmark against my static rules: buy-and-hold x1, constant x2, constant x1.8.

### 3. White-box auditing (non-negotiable)
Per [[Small AI vs Big AI]]: the learned policy must be distilled into an interpretable surface (policy heatmap over vol×sentiment; decision-tree distillation) and narrated by an LLM explainer: "The agent de-levers at VIX>28 because simulated decay exceeds expected drift — here are the 500 paths that taught it that." If the policy can't be explained, it doesn't ship. Fees, spreads, borrow costs, and taxes are first-class simulation citizens — the "hidden gears" my audits always exposed.

## What this is NOT
Not financial advice, not a live-money bot. It is an **educational simulator** continuous with the Quantified Self-Financier mission: letting anyone stress-test guru claims against math. See [[Cognitive Preservation]] — the user must form a hypothesis before the simulator reveals its policy.

## Testable predictions
1. Regime-conditional dynamic leverage beats constant x1.8 on risk-adjusted (Calmar/Sharpe) terms out-of-sample.
2. Sentiment features add measurable lead time to regime-shift detection vs. price-only models.
3. The distilled policy substantially reproduces my hand-derived table in the three regimes — validating the 2022 research as a human-learned RL policy.

→ Architecture: [[Architecture - Investing Simulation Lab]]. PoC: [[Project 3 - Leveraged ETF AI Simulator]].
