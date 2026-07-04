---
tags: [architecture, quant-finance, reinforcement-learning]
implements: "[[Hypothesis - AI-Augmented Investing Simulator]]"
---
# Architecture: Investing Simulation Lab

A white-box laboratory for auditing dynamic leverage strategies — the modernization of [[Leveraged ETF Research]].

```
┌────────────┐  ┌──────────────┐  ┌─────────────────────────┐
│ MARKET DATA│  │ NEWS/TEXT    │  │ SCENARIO GENERATOR      │
│ yfinance/  │  │ feeds        │  │ regime-switching Monte  │
│ Polygon    │  │              │  │ Carlo + block bootstrap │
└─────┬──────┘  └──────┬───────┘  │ + stress scenarios      │
      ▼                ▼          └───────────┬─────────────┘
┌────────────┐  ┌──────────────┐              │
│ REGIME     │  │ SENTIMENT    │              │
│ MODEL      │  │ AGENT (LLM/  │              │
│ HMM on vol │  │ FinBERT)     │              │
└─────┬──────┘  └──────┬───────┘              │
      └───────┬────────┘                      │
              ▼                               ▼
┌─────────────────────────────────────────────────────────┐
│ GYM ENVIRONMENT: LETF mechanics done RIGHT               │
│ daily reset · fees · borrow costs · spreads · taxes      │
│ (the "hidden gears" — see Volatility Decay)              │
└──────────────┬──────────────────────────────────────────┘
               ▼
┌────────────────────┐    ┌───────────────────────────────┐
│ RL AGENT (PPO/SAC) │ →  │ AUDIT LAYER                   │
│ leverage ∈ {0..3}  │    │ policy heatmaps · tree        │
│ blended actions    │    │ distillation · LLM explainer  │
└────────────────────┘    │ benchmark vs static x1/x1.8/x2│
                          └───────────────────────────────┘
```

## Design rules
- **Simulator fidelity before intelligence**: the LETF daily-reset environment is validated against real LETF price histories (TQQQ, SSO...) before any RL training. Garbage env → garbage policy.
- Train on synthetic path ensembles, evaluate strictly out-of-sample; report distributions, not single backtests.
- Every learned policy ships with its interpretable distillation or it doesn't ship ([[Small AI vs Big AI]]).
- Static benchmarks from [[Volatility Decay]] (x1, x2, x1.8 blend) are permanent regression tests — the AI must *prove* it beats the 2022 human policy.

## Stack
Python · Gymnasium custom env · Stable-Baselines3 (PPO/SAC) · hmmlearn/pomegranate (regimes) · Claude API or FinBERT (sentiment) · vectorbt/empyrical (metrics) · Streamlit dashboard.

→ Built in [[Project 3 - Leveraged ETF AI Simulator]].
