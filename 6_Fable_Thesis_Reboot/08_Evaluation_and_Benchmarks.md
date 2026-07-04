---
tags: [fable-reboot, evaluation, benchmarks]
status: seed
---
# 08 — Evaluation & Benchmarks: How the Reboot Earns Its Claims

The reboot's credibility rests on one discipline: **the 2019 methods are registered baselines, and nothing replaces them without beating them on a declared scoreboard.** This file is that scoreboard's constitution. Harness before system (master-prompt rule 3): no program builds a candidate until its benchmark exists.

## Baseline registry

| ID | Baseline (frozen as specified in the vault) | Source | Challenged by |
|---|---|---|---|
| B1 | Expert-elicited BN with [[Synthetic Nodes]], five building rules, 7-step method | [[Bayesian Cost Overrun Prediction]] | Program 1 |
| B2 | Questionnaire-based IB2M maturity assessment | [[Invariant-Based Maturity Model (IB2M)]] | Programs 1–2 |
| B3 | Static agilification allocation (NES quadrants, one-time) | [[Organizational Ambidexterity and Agilification]] | Program 2 |
| B4 | Hand-derived leverage table + constant ×1.8 | [[Leveraged ETF Research]] | Program 3 |
| B5 | Periodic triaxial Kraljic scoring | [[Green Procurement Kraljic Study]] | Program 4 |
| B6 | Conventional-SOTA per slot (hill-climbing/PC, PPO, CP-SAT, GNN, TabPFN…) | [[02_SOTA_Capability_Map]] | Evolution targets T1–T6 |

B6 matters: evolved algorithms must beat not only 2019 but the *best off-the-shelf 2026 method*, or evolution wasn't worth its compute.

## Metric families (every experiment card reports all that apply)

1. **Predictive quality** — Brier, log-loss, AUROC where discrete; CRPS where continuous.
2. **Calibration** — ECE, reliability diagrams, conformal coverage at declared levels. *A better Brier with worse calibration is a regression, not progress.*
3. **Causal validity** — edge F1 / SHD vs. ground truth (synthetic worlds); interventional accuracy: predicted vs. simulated effect of do-operations; confounding stress tests (deliberately planted correlational shortcuts must not be learned).
4. **Lead time** — how many days/cycles earlier than the baseline a true warning fires, at matched false-alert rate (ROC over time).
5. **Cost** — expert-minutes of elicitation, compute, data acquisition, integration effort. The headline chart of Program 1 is the *quality × elicitation-cost frontier*.
6. **Auditability** — structured rubric (0–5 per item): can a domain expert (a) restate the decision logic unaided, (b) identify which evidence drove a given output, (c) predict the artifact's behavior on a new case, (d) locate and articulate a disagreement? Scored by blinded human panel + LLM-judge pre-screen with measured human agreement; the human panel is authoritative.
7. **Robustness** — performance under distribution shift, adversarially-searched scenarios, and input-noise injection; sim-to-real gap wherever a simulator trained anything.
8. **Fidelity** — for every distilled artifact: behavioral agreement between distillate and oracle on held-out cases, with the disagreement cases enumerated, not just counted.

## Protocol rules

- **Registered reports.** Before any evolution run or model comparison: hypotheses, metrics, baselines, and stopping rules are committed to Git. Post-hoc metric shopping is void.
- **Held-out reality.** Real-world anchors (the 20-project structure, the 2018–2022 market record, real supplier cases) are final-validation only — never inside a training or evolution loop. Synthetic benchmark variants rotate per generation to blunt benchmark-hacking (see [[03_Algorithm_Evolution_Lab]] guardrail 2).
- **Ablations are mandatory** for any composite system: each layer (expert priors, LLM features, evolved component) removed in turn; a layer that ablates to zero effect is removed from the architecture, whatever its narrative appeal.
- **Null results are deliverables.** "B1 survives; the structure-posterior hybrid failed calibration at n=20" is a publishable card that *strengthens* the 2019 thesis. The reboot's honesty is its product.
- **Inherited predictions ledger.** The testable predictions already committed in folder 3 (≥80% edge agreement at ≤10% cost; ≥0.7 maturity-score correlation; regime policy beats ×1.8; sentiment leads vol; weeks-earlier supplier detection; evolved policy rediscovers the 2022 table) are imported here verbatim as pre-registered hypotheses — the reboot inherits its predecessors' bets and must grade them publicly.
- **Red-team pass before promotion.** The adversarial critic agent + one human attempt to break every promotion candidate: benchmark hacking, leakage, prompt-sensitivity, cost-assumption fragility. Findings attach to the experiment card permanently.

## The headline exhibit

A single evolving document, `REBOOT_SCORECARD.md` (produced by the future project, not this seed): per program — baseline, best conventional challenger, best evolved candidate, frontier plot (quality × cost × auditability), and the current verdict: **`2019 holds` / `2026 dominates` / `frontier trade-off — human choice required`**. That third verdict, honestly reported with the frontier attached, is the thesis philosophy ([[Small AI vs Big AI]], [[Cognitive Preservation]]) expressed as an evaluation result: the machine presents the trade-off; the human chooses the operating point.
