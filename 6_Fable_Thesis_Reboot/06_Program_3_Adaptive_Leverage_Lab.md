---
tags: [fable-reboot, program, quant-finance, policy-evolution]
status: seed
---
# 06 — Program 3: The Adaptive Leverage Lab

**Reboots:** [[Leveraged ETF Research]] + [[Volatility Decay]] → beyond [[Hypothesis - AI-Augmented Investing Simulator]] and [[Architecture - Investing Simulation Lab]]. Still a **truth machine, not a trading bot**: educational simulator, no live money, anti-guru by construction.

## Objective (technology-free)

Discover, stress-test, and *explain* dynamic leverage policies that dominate static leverage on risk-adjusted terms across market regimes — under full cost realism (fees, spreads, borrow, taxes) — and package the result so any user can audit why the policy does what it does and test it against their own beliefs.

## Where the reboot goes beyond the modernization hypothesis

The existing hypothesis proposes HMM regimes + PPO + distillation. The reboot inverts the pipeline:

1. **Evolve symbolic policies directly (T4) instead of distilling neural ones.** Deep RL then distillation risks a fidelity gap on exactly the tail events that matter. The reboot's primary track searches *directly* in human-readable policy space — decision lists and algebraic rules over (regime posterior, realized vol, drawdown, term structure, sentiment) — via the [[03_Algorithm_Evolution_Lab]] loop. PPO/SAC and decision-transformer tracks run as performance oracles: if neural beats symbolic by more than the interpretability premium we accept, that gap is *reported*, and the evolution loop mines the neural policy's behavior for new symbolic primitives. The 2022 hand table (calm→×3, moderate→×2, extreme→×1, long-run ≈×1.8) is the seed individual of generation zero — the reboot literally evolves Felipe's policy.
2. **World-model-grade scenario generation.** Beyond calibrated regime-switching Monte Carlo: neural market simulators trained across decades and instruments, generating paths with realistic vol-clustering, jumps, and liquidity droughts — plus *adversarial scenario search*: an agent explicitly searching for the path distribution that breaks a candidate policy. A policy's report card includes the scenario that hurts it most. No 2019-era method could compute its own worst case.
3. **Regime model as posterior, not oracle.** Regime-switching models, Bayesian online changepoint detection, and LLM-scored macro-sentiment streams fused into a regime *posterior*; policies consume the posterior (uncertainty included), never a hard label — de-levering on regime *uncertainty* itself is a hypothesis the evolution loop can discover.
4. **Anti-overfitting as protocol, not virtue.** Walk-forward with embargo, deflated Sharpe / probability of backtest overfitting reported on every card, synthetic-world training with the real 2018–2022 record held out as final validation only, and a registered-report discipline: metrics and baselines declared before each evolution run.

## Candidate architecture (v0)

Scenario engine (regime-switching MC → neural simulator) · regime-posterior service · policy population under the T4 evolution loop · cost-realism layer (first-class, per the "hidden gears" audits) · explanation surface: policy heatmaps over vol×sentiment, counterfactual path narratives ("the 500 simulated paths that taught it to de-lever above VIX 28"), and a *user-hypothesis-first* interface per [[Cognitive Preservation]] — the user must state their expected policy before the lab reveals the evolved one.

## Evaluation

- Out-of-sample (synthetic + held-out real): Calmar, deflated Sharpe, max-drawdown recovery time vs. baselines {buy-and-hold ×1, constant ×2, constant ×1.8, 2022 hand table, PPO}.
- **The 2022-validation test:** does the evolved policy rediscover the hand table in its three regimes? (Inherited prediction — would confirm the human research as a manually-learned optimum.) Where it deviates, each deviation gets a causal explanation or the policy is rejected.
- Robustness: performance under adversarially-searched scenarios; turnover/cost sensitivity; sentiment-feature ablation (does sentiment genuinely lead vol regimes?).

## Deliverables

Simulator + evolution harness (sibling to [[Project 3 - Leveraged ETF AI Simulator]], not a modification of it); policy hall-of-fame with lineage; a public-grade "guru-claim stress test" mode — paste a claimed strategy, watch it face the adversarial scenario engine.
