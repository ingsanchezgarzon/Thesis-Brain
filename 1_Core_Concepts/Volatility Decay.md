---
tags: [core-concept, quant-finance]
---
# Volatility Decay (Leveraged ETFs)

The mechanical erosion of leveraged ETF (LETF) capital caused by **daily rebalancing** + the **mathematical asymmetry of returns** (a −10% loss needs +11.1% to recover; leverage multiplies the required climb).

## Core mechanics
- LETFs reset leverage every 24h → **path dependency**: the sequence of returns matters as much as the destination.
- Flat-but-volatile markets turn index gains into LETF losses (e.g., +2% then −1.9%: index +0.06%, x3 ETF −0.04%).

## My empirical findings (see [[Leveraged ETF Research]])
- Nasdaq 2018–2022: 80% of daily moves within −1.27%/+1.53%. Winning leverage by volatility regime: calm → x3, moderate → x2, extreme → x1.
- **Optimal long-run leverage ≈ x1.8** (Tony Cooper), achievable by mixing x1/x2 (e.g., 20/80).
- Risk taxonomy: SCHD-class (low risk, steady dividends) → SPHDx5 (high return/high risk) → SPYDx2/US500x2 (more risk than return) → SPYDx5 ("deficient financial decision").

## Three golden rules
1. Volatility is the silent thief. 2. Leverage is for sprints, not marathons. 3. Respect the limits of x2.

## Modernization
→ [[Hypothesis - AI-Augmented Investing Simulator]]: the "winning leverage per volatility regime" table is essentially a **policy** — a natural target for regime detection + reinforcement learning.
