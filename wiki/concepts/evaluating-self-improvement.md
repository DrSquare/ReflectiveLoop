---
title: "Evaluating Self-Improvement: Feedback, Selection, and Transfer"
category: concepts
tags: [evaluation, transfer, harness, self-improvement]
---

## What must be separated

An improvement loop can improve development scores, generalize to new tasks, transfer between models, or improve the procedure that generates future improvements. These are separate claims. The relevant experimental unit may be a candidate harness, a task, a stream, a continuous episode, or an independently trained system.

## Evidence boundaries

| Paper | What the protocol supports | What it does not establish |
|---|---|---|
| [[self-improving-agents/xu-2026-adapting-the-interface-not-the]] | Training-derived environment harnesses frozen for held-out tasks and reused across 17 additional models | Transfer to an entirely new environment, or a learned editor |
| [[self-improving-agents/zhang-2026-self-harness-harnesses-that-improve]] | Same-model edit generation with two-split regression gates | Untouched-test generalization: the held-out score participates in edit acceptance |
| [[self-improving-agents/karten-2026-prime-agent-a-self-improving]] | Persistent runtime operation and mixed within-model end-to-end comparisons | A causal attribution of the external ARC headline comparison to self-improvement alone |

Life-Harness makes the training/test boundary explicit: final interventions are frozen, although the runtime still reacts to the current episode. Its cross-model evidence is within the learned environment interfaces. [pp. 2, 7](https://arxiv.org/pdf/2605.22166v1#page=7)

Self-Harness hides regression tasks from the proposer but repeatedly uses their scores in its promotion gate. The gate is part of the optimizer. Its reported 40.5% to 61.9% MiniMax result therefore concerns a selection-exposed split, even though the authors call it held out. A third untouched test would assess selection generalization. [Algorithm 1, p. 4; Section 3.4, p. 7; Figure 4, p. 9](https://arxiv.org/pdf/2606.09498v1#page=4)

Prime Agent explicitly describes ARC reference scores as external, since its own native-harness reruns underperformed published scores. The headline comparison combines different evaluation configurations. Table 1 also contains losses and no uncertainty intervals. These limitations matter when using the system as evidence for a learned refinement mechanism. [p. 7](https://arxiv.org/pdf/2608.23552v1#page=7)

## Recommendations derived from the papers

### Additional full-text controls

[[self-improving-agents/gao-2026-experience-funnel-a-state-policy]] separates training, selection validation, and test reporting, and measures consolidated policies with full, residual, or no state. It does not demonstrate a single learned procedure transferred between environments. Its main SearchQA value (62.4%) differs from the ablation value (63.6%), without a clear protocol reconciliation; repeated-run uncertainty is promised but absent from displayed final tables. Preserve these discrepancies rather than pool the figures. [PDF pp. 5-7](https://arxiv.org/pdf/2609.08919v1#page=5)

[[self-improving-agents/zhang-2026-harnesscompass-guiding-automatic-harness-evolution]] has 50 evolution tasks and 450 untouched tasks; 54% to 66% is the evolution-set headline, whereas the held-out comparison is 51.6% to 60.4%. The cumulative feedback ablation regresses on held-out tasks before merging recovers it. Five versus twenty search turns is not an equal-compute result because each turn can involve different candidate and feedback work. [PDF pp. 5-6](https://arxiv.org/pdf/2608.01918v1#page=5)

[[self-improving-agents/lou-2026-autoharness-improving-llm-agents-by]] separates legal-action testing over 145 environments from strategic performance on 32 games and complete code-policy evaluation on 16 games. Its generated policies are environment-specific, and finite rollout legality is not a proof of universal validity. [PDF pp. 3-6](https://arxiv.org/pdf/2603.03329v1#page=3)

[[self-improving-agents/park-2026-autosaddler-automatic-harness-optimization-with]] provides group-disjoint evaluation for GAIA2 and SWE-Bench Pro, but only random task holdout for Terminal-Bench 2.0. Three test executions are not three optimizer runs. Its tables imply base gains of 9.0/9.6/10.0 points, while Section 5.2 contains arithmetic mistakes; retain table endpoints and recompute deltas explicitly. [PDF pp. 7-8, 20-21](https://arxiv.org/pdf/2608.23041v1#page=7)

1. Reserve final tasks from proposal feedback, score-based selection, early stopping, and regression acceptance. Report selection-exposed results separately.
2. For online task streams, score each task before its feedback changes later behavior. Test different stream orders and clean restarts; report adaptation as such.
3. Distinguish transferred artifacts from transferred algorithms. Preserve an unchanged evaluator and task distribution while estimating an editor's learning-to-improve ability.
4. Match total expenditure, including failed proposals, teachers, replay verification, and descendant agents. Report quality-cost curves when one scalar budget cannot match all resources.
5. Record harmful updates and uncertainty across independent searches or training runs, not just the best candidate's benchmark score.

## Post-training compatibility controls

[[self-improving-agents/yu-2026-co-evolving-harnesses-and-models]] shows why harness transfer cannot substitute for evaluation after post-training. Whole-trajectory imitation harms all seven Qwen tasks despite upward reuse. Revised v2 reports +8.2 points on six tasks with headroom versus +0.9 from matched self-training (reported Welch test, not paired query inference). Evaluate the same update under both harnesses and compare student-state/whole-trajectory supervision. [Table 1, PDF p. 5](https://arxiv.org/pdf/2609.09134v2#page=5)

V2 replaces failure-conditioned judge shares with deterministic rule-based rates across all runs on three tasks: planning defects 2.2→12.2% after imitation and 0.6% after correction. The anomaly correction variant in the failure analysis differs from the main table; timing for SFT alone omits full adaptation cost. [Table 3 and Appendices B–D, PDF pp. 6–12](https://arxiv.org/pdf/2609.09134v2#page=6)

## Operational adaptation and diagnostic evidence

[[self-improving-agents/li-2026-auto-recsys-harnessing-autonomous-research]] reports a 31-iteration, one-model trajectory: operational fixes fall 4.0 → 1.3, rise after a baseline change, then recover to 0.5 with 5/6 late iterations requiring no operational fix. Implementation debugging is excluded. No controlled component ablation separates playbook maturation from human assistance, task mix, or infrastructure changes. Human-attention savings and a longest autonomous session are observations, not a controlled scientific-quality result. [PDF pp. 10–13](https://arxiv.org/pdf/2609.10922v1#page=10)

[[self-improving-agents/yue-2026-ecdysis-efficient-and-effective-training]] uses training-only acceptance followed by frozen evaluation on 20 test tasks per τ² subset, each with three reset trials, and reuses evolved harnesses across five models. Its 18.56% headline is relative improvement across three datasets (58.67% → 69.56%); the two-τ²-domain mean is 46.67% → 59.33%. Full FDCR's maximum 1.84× training speedup is distinct from aggregation-only's 3.23×. The quarter-data example has lower accuracy and Pass^3 than full data despite much lower reported cost. [PDF pp. 6–9, 12, 18–19](https://arxiv.org/pdf/2609.11677v1#page=6)

Additional controls suggested by these papers are to count human interventions and operational fixes separately from task/scientific success, distinguish transferred templates from transferred contents or algorithms, and test failure-attribution labels with counterfactual repairs. Report repeated independent optimization runs as well as repeated task trials. A fresh rollout on a training task remains selection evidence; an ungated memory update remains ungated even when stored through deterministic code. These are wiki recommendations, not experiments performed by either paper.

The existing seed review already identifies related limits in [[self-improving-agents/lee-2026-meta-harness-end-to-end]], [[self-improving-agents/hebbar-2026-sia-self-improving-ai]], and [[self-improving-agents/zhang-2026-hyperagents]]. See [[overviews/self-improving-llm-agents]] and [[concepts/procedural-self-improvement]] for the mechanism comparison.

[[self-improving-agents/zheng-2026-dream-rsi-recursive-self-improvement]] motivates replay vs live evaluation: stored branches lack support for unobserved continuations and changing schedules may change discovery context. Test independent replay worlds and new live rollouts and count editor/evaluator costs. [PDF pp. 5–6, 21–23](https://arxiv.org/pdf/2609.14858v1#page=6)

[[self-improving-agents/wang-2026-paretorsi-gym-can-ai-agents]]: Agent-controlled post-training data curation; the agent sees proxy data and scores, while held-out generalization reveals small average gains and cross-domain regressions. [Pinned results](https://arxiv.org/pdf/2610.34386v1#page=7).

[[self-improving-agents/lin-2026-language-models-learn-to-improve]]: RL trains a research-proposal generator against a surrogate grounded in actual training experiments; periodic real execution limits reward-model drift. [Pinned results](https://arxiv.org/pdf/2610.23344v2#page=9).

[[self-improving-agents/liao-2026-tool-verification-for-test-time]]: Tool-verified voting shapes online pseudo-labels for GRPO; noisy verification remains a limiting factor. [Pinned results](https://arxiv.org/pdf/2603.02203v2#page=8).

[[self-improving-agents/chen-2026-harnessforge-joint-harness-and-policy]] adds crossed harness/policy evaluations: final matched API-Bank 77.19 vs final harness paired with earlier policies 71.93 and final policy with earlier harnesses 71.06; compare pair-specific rather than unconditional additive gains. [PDF p. 7](https://arxiv.org/pdf/2606.01779v1#page=7)

[[self-improving-agents/zhang-2026-memdist-memory-guided-self-distillation]] — Selective memory-to-weight self-distillation with validation-gated parent replacement; compare gains against held-out task completion and full cost. [PDF](https://arxiv.org/pdf/2612.44208v1#page=1).

[[self-improving-agents/tao-2026-skill-recursive-self-improvement-for]] — Self-editable meta-skill improves later task-skill search by 4.8 points over its seed ablation on SkillsBench; no weight co-training. [PDF](https://arxiv.org/pdf/2610.35434v1#page=1).

[[self-improving-agents/srikanth-2026-recursive-self-improvement-of-ai]] — Seven accepted research-agent rewrites transfer to separate benchmarks, but matched ignition test finds no advantage for evolved outer optimizer. [PDF](https://arxiv.org/pdf/2609.26457v1#page=1).

[[self-improving-agents/xu-2026-do-better-answers-make-better]] — Matched factual-rehearsal control shows large direct-answer gains but compositional losses and no convincing faster subsequent learning. [PDF](https://arxiv.org/pdf/2612.42271v1#page=1).

[[self-improving-agents/lu-2026-procedural-graphs-self-evolving-execution]] evaluates structurally valid edits against the retained graph's cached validation score and accepts ties. Its 20-episode EnterpriseArena selection split has five-point survival increments; individual decisions are noisy, and cached nondecrease is not a guarantee of monotonic expected performance. The returned Round 9 graph achieves 85% test survival versus 0% unguided, whereas Round 7's observed 95% is an intermediate checkpoint. Reporting the returned graph avoids selecting a test winner after the fact. [PDF pp. 5, 10, 24, 32–33](https://arxiv.org/pdf/2609.09153v1#page=32)

[[self-improving-agents/liu-2026-recursive-self-deterioration-when-coupled]] — Narrowing claim: even if isolated skill, memory or weight updates look beneficial, joint effects need a factorial and protected independent readout; the demonstrated boundaries concern specified feedback dynamics rather than real LLM-agent generalization. [PDF pp. 7–11](https://arxiv.org/pdf/2612.31822v1#page=7)

[[self-improving-agents/li-2026-ruler-si-noise-calibrated-adaptive-validation]] — Adds budget-matched evidence for noise-adaptive validation. Potentially useful for domain-specific reward noise, while running independent protected outcomes remains necessary. [PDF pp. 6–10](https://arxiv.org/pdf/2612.43788v1#page=6)

[[self-improving-agents/modelscope-2026-continual-self-improvement-for-personal]] — Adds empirical evidence of heterogeneous transfer and personalization: common policy optimization can improve averages while some domains/users regress; context and individual history labels provide separate signals. This supports domain- and user-aware validation, not a proof of separately trained RSI per domain. [PDF pp. 9–10, 15](https://arxiv.org/pdf/2612.46397v1#page=10)

## December 31 — Version attribution, noisy feedback, and transfer

[[self-improving-agents/lu-2026-rsi-opt-recursive-self-improvement]] — Strengthens model-by-task transfer interaction: a reusable optimizer is not a uniformly useful optimizer, and the consumed artifact differs from the ability to improve future artifacts. Relate to ParetoRSI-Gym and HarnessForge. [Pinned PDF](https://arxiv.org/pdf/2610.32026v1).

[[self-improving-agents/ma-2026-what-carries-forward-after-failure]] — Narrows second-order RSI evidence: measure proposal, accepted distinct version, use and independent benefit separately before attributing transfer; shared repair can be valuable without learning a better improver. Compare AIDE² and Skill∞. [Pinned PDF](https://arxiv.org/pdf/2612.08379v1).

[[self-improving-agents/sun-2026-which-self-improvements-should-we]] — Strengthens distinction between protected validation and repeatedly exposed benchmark. Complements Ruler-SI: noise/budget efficiency is not a simultaneous adaptive-reuse guarantee. Separate proposer observations from promotion-test evidence. [Pinned PDF](https://arxiv.org/pdf/2609.33180v2).

[[self-improving-agents/wang-2026-reascent-recursive-self-improvement-beyond]] — Extends model-training loop comparison with acquisition/forgetting measurement; distinguish improvement in a fixed task from improvement of the update process and count all distillation costs. Compare MemDist and Do Better Answers Make Better Learners. [Pinned PDF](https://arxiv.org/pdf/2612.45062v1).

[[self-improving-agents/zhou-2026-self-evolving-ai-agents-acquire]] — Strengthens evidence for reusable procedural memory in authentic experiments while narrowing universality: transferred know-how works with domain-specific models, measured feedback and instrument constraints. Compare ModularRSI and Memory Self-Play. [Pinned PDF](https://arxiv.org/pdf/2612.48797v1).

[[self-improving-agents/zhan-2026-evimap-measured-evidence-as-memory]] — Strengthens need to store actual paired evidence rather than narrative credit; rerun the unchanged parent, not just the child, to detect lucky success. Compare Ruler-SI and REUSE for gate efficiency versus statistical guarantees. [Pinned PDF](https://arxiv.org/pdf/2612.48915v1).

[[self-improving-agents/ma-2026-return-to-the-rules-black]] — Provides a benchmark comparator for domain-specific artifact optimization and changing evaluator populations. Use fixed anchors and cost/accounting, but require common-start matched improver test before claiming recursion. [Pinned PDF](https://arxiv.org/pdf/2612.49047v1).

## January 1 — What to improve, independent verification, and adaptation transfer

[[self-improving-agents/cuconasu-2026-learning-what-to-improve-group]] — Strengthens group/domain-specific target discovery; a transferable optimizer still needs local evidence and an independently protected release gate. Compare continual personal agents and REUSE: the learned diagnostic criterion is not itself an independent certification of improvement. [Pinned PDF](https://arxiv.org/pdf/2612.50973v1).

[[self-improving-agents/chen-2026-robust-rsi-fault-repair-in]] — Strengthens the distinction between performance gate and semantic correctness gate; preserve verified repairs independently of selected checkpoint. Compare EviMap, EnvHarness and Recursive Self-Deterioration. [Pinned PDF](https://arxiv.org/pdf/2612.50976v1).

[[self-improving-agents/yang-2026-physical-rsi-gym-an-evaluation]] — Directly narrows universal RSI claims: transfer of task competence differs from ability to learn the target, and prior gain need not survive. Compare EmbRSI-Bench, ParetoRSI-Gym and eSPIRIT. [Pinned PDF](https://arxiv.org/pdf/2612.50975v1).

[[self-improving-agents/hu-2026-peacodec-automatic-compressor-discovery-with]] — Supports versioned external memory and trusted dev-score records; narrows claim that context resets lower total costs or improve the improver. Compare EviMap and RSI-Kernel. [Pinned PDF](https://arxiv.org/pdf/2612.51042v1).

[[self-improving-agents/hua-2026-learning-to-evolve-skill-policy]] — Relevant learned skill extractor/solver co-evolution comparator for CoSkill and MemDist; reward the quality of the evolved policy, not a large gap from a degraded baseline. No independent common-start transfer test of a learned outer optimizer. [Pinned PDF](https://arxiv.org/pdf/2612.32082v1).

[[self-improving-agents/zhang-2026-understanding-the-recursive-in-recursive]] — Strengthens the shape of an appropriate second-order test: same experience, updater budget and held-out deployment, while narrowing inference from a favorable replicate. Relate to AIDE², RSI-Opt and Skill∞. [Pinned PDF](https://arxiv.org/pdf/2612.33075v1).

[[self-improving-agents/tan-2026-metarsi-rsi2-a-meta-recursive]] — Strengthens direct test of revisable orchestration with typed write boundaries; narrows universal RSI claim to verifier-supported tasks and observed finite horizon. Compare Hyperagents, CoSkill and AIDE². [Pinned PDF](https://arxiv.org/pdf/2609.06396v2).

[[self-improving-agents/xu-2026-harness-2-recursive-agent-harnessing]] relies on verifier-blind behavioral probes, not absence of a hidden evaluation: one blind selector chose a 55-scoring artifact over a 95 one; shared wrong premises also persist. Audit both selected and discarded changes with independent domain-specific evaluation. [PDF pp. 25–26](https://arxiv.org/pdf/2610.14224v1#page=25).

[[self-improving-agents/murphy-2026-model-discovery-agent-llm-assisted]] uses explicit likelihoods and novel-intervention forecasting; good prediction need not identify a unique mechanism, and sample-efficiency gains do not establish compute efficiency or a better improver. Report matched common-cohort loss and all-cell failure-inclusive pass rate separately. [PDF pp. 2, 5, 8, 37–38](https://arxiv.org/pdf/2608.09696v5#page=37).

[[self-improving-agents/neohorse-2026-neohorse-1-towards-recursive-self]] — Adds a practical bridge from serving observations to post-training; distinguish demand proxy from actual deficiency and separately test the next data-selection policy after updating the model. The single pass cannot establish recursive acceleration.

[[self-improving-agents/zhang-2026-skill-lock-in-silent-retirement]] — Strengthens the argument for domain- and routed-task-specific causal evaluation of a skill; retirement and admission have asymmetric objectives, and repeated inspections require appropriate error control. Certification is not a demonstrated second-order improvement.

[[self-improving-agents/wang-2026-cadence-bounded-two-tempo-recursive]] — The separation of verified local skill, persistent playbook and held-fixed acceptor complements harness work; it supports inspectable bounded artifact evolution, not evolution of the improver.

[[self-improving-agents/zhang-2026-rewriting-their-own-rules-verifier]] — Narrows the evaluator-failure claim: a gate can reject repairs even if the optimizer proposes them, and failure to improve need not be new harm. Independently evaluate proposer, selector and behavior across models.

[[self-improving-agents/arslan-2026-one-label-to-identify-not]] — A few external labels can identify a reusable task-specific reward procedure rather than directly correcting isolated outputs. This parallels active experimental disambiguation in Model Discovery Agent; neither demonstrates universally valid self-generated rewards.
