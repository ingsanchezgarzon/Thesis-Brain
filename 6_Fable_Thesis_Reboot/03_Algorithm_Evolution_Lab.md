---
tags: [fable-reboot, algorithm-evolution, program-search, core]
status: seed
---
# 03 — The Algorithm Evolution Lab

The reboot's central methodological upgrade. In 2019, RQ3 was *"which existing AI technique fits?"* In 2026, algorithm design is itself a search problem: LLM-driven evolutionary program search (the AlphaEvolve/FunSearch lineage) has demonstrated discovery of genuinely novel algorithms — better matrix-multiplication schemes, new combinatorial constructions, improved scheduling heuristics — by pairing a frontier model's proposal ability with a merciless automated evaluator. The lab applies that loop to the thesis's own algorithm slots.

**Thesis-fit is exact:** evolved artifacts are *programs* — readable, diffable, auditable. Evolution under an interpretability budget produces [[Small AI vs Big AI|Small AI]] artifacts using Big AI as the search engine. The black box lives in the *discovery loop*, never in the *deployed artifact*.

## The loop

```
┌────────────────────────────────────────────────────────────┐
│ 1. SEED       Population initialized with: 2019 baseline   │
│               algorithm + textbook SOTA + naive variants   │
│ 2. PROPOSE    Frontier LLM (extended thinking) mutates /   │
│               recombines elites; every child ships with a  │
│               written rationale (design intent, expected   │
│               effect) — rationale is stored, searchable    │
│ 3. EVALUATE   Sandboxed, resource-capped execution on the  │
│               benchmark suite; fitness vector, not scalar  │
│ 4. SELECT     Quality-diversity archive (MAP-Elites style):│
│               keep the best per (performance ×             │
│               interpretability-cost × robustness) cell     │
│ 5. GATE       Periodic human review of the hall of fame;   │
│               adversarial critic agent attacks candidates  │
│               for benchmark-hacking before promotion       │
│ 6. DISTILL    Promoted algorithms get cleaned, documented, │
│               property-tested, and registered as new       │
│               baselines — the ratchet                      │
└────────────────────────────────────────────────────────────┘
```

### Fitness is a vector, never a scalar

Every candidate scored on: **task performance** (per-target metric), **calibration** (where probabilistic), **robustness** (performance under distribution shift / adversarial benchmark instances), **parsimony** (AST size, feature count, parent bounds — the five-BN-rules tradition generalized), **cost** (runtime, sample efficiency, elicitation hours consumed). Selection uses the quality-diversity archive so interpretable-but-slightly-worse candidates survive alongside raw performers; the *human* chooses the operating point on that frontier, per [[Cognitive Preservation]].

## Evolution targets

| ID | Target (the evolvable program) | Fitness core | 2019/SOTA baseline to beat |
|---|---|---|---|
| **T1** | Structure-learning heuristic for sparse-data + strong-expert-prior causal discovery | Edge F1 / SHD vs. ground-truth graphs on synthetic benchmark; prior-respect rate | Hill-climbing, PC/GES, expert-only elicitation |
| **T2** | Aggregation rules for [[Synthetic Nodes]] — symbolic functions mapping child states → parent state | Downstream target calibration + rule readability score | Hand-specified weighted aggregation from [[Bayesian Cost Overrun Prediction]] |
| **T3** | Elicitation protocols — the interview program an elicitation agent runs against experts (and against LLM-simulated experts for cheap iteration) | Calibration of elicited priors vs. realized outcomes; expert-minutes consumed | 2019 structured-interview protocol |
| **T4** | Leverage policies — symbolic decision rules over (regime posterior, vol, drawdown, sentiment) for [[06_Program_3_Adaptive_Leverage_Lab]] | Calmar/deflated-Sharpe on out-of-sample synthetic paths; readability; turnover cost | Static ×1.8, hand regime table from [[Leveraged ETF Research]], PPO policy |
| **T5** | Supplier early-warning scoring functions over TBL signal streams for [[07_Program_4_Living_Supply_Graph]] | Lead time before deterioration events × false-alert rate | Quarterly triaxial re-scoring from [[Green Procurement Kraljic Study]] |
| **T6** | Drift-factor *detectors* — programs that spot when a causal model is missing a mechanism (structural residual analysis) | Detection lead time on synthetic worlds with injected mechanism changes | Manual model review |

Start with **T1 + T4**: T1 is the thesis's scientific heart; T4 has the cheapest, most objective evaluator (a market simulator) and therefore the fastest evolution loop.

## Benchmark substrate (what the evaluator runs on)

- **Synthetic causal worlds:** generative families of ground-truth DAGs mimicking project-management topology (input maturity layers → drift mechanisms → outcome), with controllable sparsity, noise, and *deliberately misleading* correlational shortcuts — so candidates that learn correlations instead of causes are punished, not rewarded.
- **Regime-switching market generator:** calibrated to the [[Leveraged ETF Research]] historical record plus stress regimes it never contained (1929/1987/2020-style paths), so no policy can win by memorizing one history — the anti-backtest-overfitting design from [[Hypothesis - AI-Augmented Investing Simulator]].
- **Supply-network cascade simulator:** synthetic supplier graphs with injected disruptions and text-signal streams generated with known lead-lag structure.
- **Semi-synthetic anchors:** where the vault's real data exists (the 20 energy projects' structure, the 2018–2022 market record), it is *held out as final validation only* — never inside the evolution loop.

## Guardrails (evolution is powerful; treat it like a reactor)

1. **Sandboxed evaluation** — resource/time/network-capped execution; candidates never touch live systems, real money, or production data.
2. **Benchmark-hacking defense** — hidden held-out benchmark variants rotated per generation; the adversarial critic agent explicitly hunts for candidates exploiting evaluator quirks; any candidate whose held-out performance collapses is quarantined and studied (that's information about the evaluator).
3. **Evaluator evolution is human-gated** — improving the fitness function itself (the meta-loop) is allowed but every evaluator change requires human sign-off and re-scoring of the whole archive. Never let the searched and the searcher drift together unsupervised.
4. **Provenance ratchet** — every candidate carries its full lineage (parents, mutation rationale, generation); the hall of fame is Git-versioned; promoted algorithms get property-based tests encoding *why* they work before becoming baselines.
5. **Interpretability budget is a hard constraint, not a soft penalty, at promotion time** — a candidate exceeding the budget can live in the archive as a performance oracle but cannot be promoted to a deployed slot until distilled within budget (fidelity gap reported).
6. **Compute budget as fitness pressure** — fixed generation budgets force parsimonious search, mirroring the sparse-data ethos.

## Deliverables

- `evolvelab/` harness spec: population store, LLM proposer interface, sandbox runner, QD archive, lineage tracker (Claude Agent SDK + containerized evaluators).
- One **discovery report** per target: what was found, lineage of the winner, ablation vs. baselines, distilled artifact, and the hostile-reviewer section per the master prompt.
- A running **"algorithms that didn't exist in 2019" ledger** — the reboot's headline evidence, feeding [[08_Evaluation_and_Benchmarks]].
