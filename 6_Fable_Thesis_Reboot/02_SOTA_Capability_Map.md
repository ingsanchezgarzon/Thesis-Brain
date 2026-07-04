---
tags: [fable-reboot, sota, capability-map]
status: seed
---
# 02 — 2026 SOTA Capability Map

For each need of the invariant objective: what 2019 used, and the 2026-frontier candidate set the reboot may draw from. This is a menu, not a mandate — [[03_Algorithm_Evolution_Lab]] exists precisely because the best algorithm for a slot may not be on any menu yet. Candidates marked ⚗️ are natural *evolution substrates* (program-shaped, hence evolvable).

## 1. Expert knowledge elicitation

- **2019:** weeks of structured interviews; two-stage drift-factor elicitation; hand-built CPTs.
- **2026 candidates:**
  - **LLM elicitation agents** — frontier Claude models (Fable/Mythos 5 tier, Opus 4.8) with extended thinking and structured tool-use conduct adaptive interviews, propose drift factors and priors from lessons-learned corpora, and log expert deltas ([[Hypothesis - Bayesian Networks plus LLMs]], layer 1).
  - **Calibrated prior extraction** — treating an LLM as a noisy expert whose probability judgments are themselves calibrated against held-out ground truth before being admitted as priors (LLM-as-prior with a measured reliability curve).
  - **Natural language → probabilistic program compilation** — expert narrative compiled directly into a probabilistic program (NumPyro/Gen/PyMC) rather than into CPT tables; the program *is* the auditable artifact.
  - ⚗️ **Evolvable elicitation protocols** — the interview script itself as a program, scored by downstream calibration of what it elicits (target T3 in `03`).

## 2. Causal structure: elicit → discover under priors

- **2019:** structure fully expert-specified under the five BN rules.
- **2026 candidates:**
  - **Bayesian structure posteriors via GFlowNets / MCMC over DAGs** — output a *distribution* over causal graphs instead of one graph; expert knowledge enters as soft structural priors; disagreement between posterior modes is surfaced to humans as a decision, not hidden.
  - **Amortized / foundation-model causal discovery** — models pre-trained across thousands of synthetic causal systems that propose structure zero-shot from data, with LLM-derived variable semantics as side information.
  - **Differentiable discovery (NOTEARS lineage) with hard interpretability constraints** — parent bounds and forbidden edges from the five-rules tradition enforced as constraints, generalizing [[Synthetic Nodes]] parsimony.
  - **LLM-guided hypothesis generation + statistical falsification** — LLM proposes mechanisms from documents; conditional-independence tests and interventional data (where available) confirm or kill them.
  - ⚗️ **Evolved discovery heuristics** — search the space of structure-learning heuristics for sparse-data + strong-prior regimes (target T1 in `03`).

## 3. Inference & prediction under sparse data

- **2019:** discrete BN inference; synthetic nodes to tame CPT explosion.
- **2026 candidates:**
  - **Prior-fitted networks (TabPFN-class)** — transformers amortizing Bayesian inference on small tabular problems; strongest known few-shot tabular predictors; use as a *challenger* to test whether expert structure still adds value.
  - **Hierarchical Bayesian models in modern PPLs** — partial pooling across projects/suppliers/regimes; the honest 2026 successor to hand-tuned CPTs.
  - **Simulation-based inference (SBI)** — when the forward model is a simulator (market, project portfolio, supply network), neural posterior/ratio estimation replaces intractable likelihoods.
  - **Conformal prediction everywhere** — distribution-free coverage guarantees wrapped around *any* point predictor; the reboot's default honesty layer.
  - **Jeffrey's/soft evidence pipelines** — LLM-extracted signals with confidence enter as virtual evidence (kept from [[Hypothesis - Bayesian Networks plus LLMs]], layer 2 — this idea was already 2026-grade).

## 4. State estimation from traces (the "maturity from traces" dream)

- **2019:** questionnaires; flagged as future work in the thesis perspectives.
- **2026 candidates:**
  - **Multimodal agent trace-mining** — agents reading Jira/Git/minutes/contracts and emitting typed, provenance-carrying observations (the Observer/Scout agents of [[Hypothesis - Agentic Project Management]] and [[Hypothesis - Dynamic Supply Chain Resilience]]).
  - **Learned latent state representations** — sequence models over event streams producing a latent org-state; then *test* whether IB2M-style invariants emerge as interpretable factors (RQ1-2026), rather than assuming them.
  - **Entity-resolved dynamic knowledge graphs** as shared memory ([[Architecture - Dynamic Knowledge Graph Layer]]), now buildable with LLM extraction + embedding dedup at negligible cost.

## 5. Decision & policy learning

- **2019/2022:** hand-derived leverage tables; OR-tools-style optimization; PPO contemplated in the hypotheses.
- **2026 candidates:**
  - **Offline RL / decision transformers** on logged + synthetic trajectories — no live exploration with real money or real projects, ever.
  - **World models** — learned or calibrated simulators (regime-switching neural market simulators, project-portfolio generators, supply-cascade models) as the training and stress-testing arena; sim-to-real gap reported as a first-class metric.
  - ⚗️ **Evolved symbolic policies** — search directly in the space of human-readable policies (decision lists, algebraic rules over state features); competitive with deep RL in low-dimensional state spaces and auditable by construction (targets T4/T5 in `03`).
  - **Distillation + verification** — when a neural policy wins, distill to a symbolic surface and *verify* fidelity; ship the distillate, keep the network as an internal oracle ([[Hypothesis - AI-Augmented Investing Simulator]], layer 3, hardened).

## 6. Algorithm design itself

- **2019:** human selects among ANN / RL / BN via eligibility criteria.
- **2026:** **LLM-driven evolutionary program search** (AlphaEvolve/FunSearch lineage): a frontier model proposes and mutates candidate programs, a sandboxed evaluator scores them, an evolutionary controller maintains a diverse elite population. Proven to find genuinely novel, superhuman constructions in mathematics and systems optimization. This is the reboot's biggest structural advantage over 2019 and gets its own lab: [[03_Algorithm_Evolution_Lab]].

## 7. Orchestration, verification, and governance

- **2019:** N/A (no agents existed).
- **2026 candidates:**
  - **Claude Agent SDK + MCP** for tool-using agents; deterministic orchestrator, structured-artifact-only communication, nodal smoke tests — the vault's own [[Multi-Agent Orchestration Principles]] are already the correct 2026 doctrine.
  - **Adversarial reviewer agents** (Sparring-Agent pattern, industrialized): every design attacked by a critic persona before human review.
  - **LLM-as-judge with rubric + spot-checked human agreement** for evaluating unstructured outputs; never the sole gate on anything consequential.
  - **Provenance and audit rails**: every claim traceable to evidence, every model output versioned in Git (already vault doctrine via [[Cognitive Preservation]]).

## 8. Explanation & interfaces

- **2019:** the BN graph *was* the explanation.
- **2026 candidates:** posterior-and-sensitivity narration agents with citations into the actual computation trace (no free-floating LLM prose); counterfactual explanations ("smallest intervention that flips the risk band"); symbolic regression over learned functions to recover closed-form relationships experts can debate.

## Selection discipline

For every slot, the reboot must run at least: (a) the 2019 baseline, (b) the strongest conventional 2026 candidate, (c) where the slot is program-shaped, one evolved candidate from `03`. Winners are decided by [[08_Evaluation_and_Benchmarks]], never by novelty.
