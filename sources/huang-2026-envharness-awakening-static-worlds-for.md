---
title: "EnvHarness: Awakening Static Worlds for Agent Learning"
authors: "Chengsong Huang, Zifeng Wang, Rujun Han, Jun Yan, Yanfei Chen, Zoey CuiZhu, Ke Jiang, Peng Xia, Han Yu, Yufan Zhuang, Yifei Ming, Jiaqi Pan, Bhavana Dalvi Mishra, Jiaxin Huang, Burak Gokturk, Tomas Pfister, Chen-Yu Lee"
year: 2026
doi: "arXiv:2608.19880"
category: [self-improving-agents]
pdf_path: "/papers/huang-2026-envharness-awakening-static-worlds-for.pdf"
pdf_filename: "huang-2026-envharness-awakening-static-worlds-for.pdf"
source_collection: arxiv
source_format: pdf
text_extractor: pdftotext-layout
text_extracted_date: "2026-09-18"
arxiv_version: "2608.19880v1"
pdf_url: "https://arxiv.org/pdf/2608.19880v1"
pdf_pages: 41
pdf_sha256: "3859eed3337e0324ef94f38ca21f69cc6daa15b5a78497680370959223d51fd4"
---

## One-line Summary

EnvHarness improves the experience available to an agent by wrapping a resettable environment with initial-state replay, interaction transformations, and task composition; a fixed designer loop targets observed policy weaknesses, and skills or RL policies learned from the adapted environments are evaluated on untouched tasks.

## 1. Document Information

- **Paper:** Chengsong Huang and 16 coauthors; Washington University in St. Louis, Google Cloud AI Research, Google Cloud, and UNC Chapel Hill. The canonical arXiv version is v1, submitted August 20, 2026; the PDF also carries an August 21 date. [PDF p. 1](https://arxiv.org/pdf/2608.19880v1#page=1)
- **Exact artifact:** [local PDF](../papers/huang-2026-envharness-awakening-static-worlds-for.pdf), 41 pages and 2,510,495 bytes. Git blob: `6c77627830248ad9baeead15859ca6d1ae72912b`. Extraction used Poppler with layout preservation; metadata-string and font warnings occurred. Independent PyMuPDF parsing recovered 41 nonempty pages, and result tables on PDF pp. 9, 10 and 35 were visually checked. Original bytes were preserved.
- **Official implementation:** [google-research/envharness](https://github.com/google-research/envharness), linked on PDF p. 1. Operational code/README observations are kept in `agenda/`, separate from paper evidence. No benchmark, training run, or code reproduction was executed.
- **Review scope:** main method/evaluation, interface/persistence design, splits, hyperparameters, examples and limitations. Citations use 1-based pages of the pinned PDF.

## 2. Key Contributions

The optimization target is the environment-facing experience rather than just the agent's prompt, weights, or skill text. External wrappers modify how the policy encounters an existing task without replacing its native scorer. EnvRigger supplies task- and policy-conditioned wrapper proposals from success/failure traces, with fresh rollouts before acceptance. This supplies a concrete environment-adaptation baseline for research on evolving skills and agent improvement. [PDF §§2-3, pp. 4-7](https://arxiv.org/pdf/2608.19880v1#page=4)

Evidence covers skills extracted on five benchmarks, a separate Qwen RL experiment on two environments, and iterative skill accumulation on SWE-bench. These are distinct protocols: the main autonomous pipeline excludes task chaining, cross-model experiments regenerate the adaptation process per model, and the designer's own update procedure is fixed. [PDF pp. 8, 10-11, 19](https://arxiv.org/pdf/2608.19880v1#page=8)

## 3. Methodology and Architecture

### Environment wrappers and their boundaries

- **Stage:** run a saved list of legal actions after reset and before the policy begins. This changes the initial state through reachable transitions, making a missing subskill necessary or pre-completing earlier subgoals. Preparation counters can be rewound via `notify_replay_complete()`. Reproducibility assumes a deterministic reset. [PDF pp. 5-6, 23](https://arxiv.org/pdf/2608.19880v1#page=5)
- **Contract:** transform or block actions before execution, rewrite the environment response, or filter observations. Hooks read a data-only state view, rather than browser/container runtime handles. Rewriting a returned response is not the same as changing the native simulator's internal transition function. Terminal verification remains delegated to the base environment. [PDF pp. 5, 19, 22-23](https://arxiv.org/pdf/2608.19880v1#page=23)
- **Chain:** combine two environments into a longer episode with a shared step budget. In the evaluated serial version, the second leg resets lazily at handoff; outcomes are cached and composite success is the conjunction of the two native verdicts. A composite objective therefore differs from one base task, even though its component verifiers are reused. [PDF pp. 5, 23](https://arxiv.org/pdf/2608.19880v1#page=23)

Layers share the same interface and can nest, but order matters: replay under an inner restriction need not produce the same state as replay followed by that restriction. The abstract contract includes `reset`, `step`, `observe`, `evaluate`, `get_env_state`, `save_state`, and `from_state`. Each benchmark still needs an adapter and a schema/prompt describing its tools and state. [PDF pp. 6, 19, 21-23](https://arxiv.org/pdf/2608.19880v1#page=21)

Persistence is deliberately weaker than arbitrary rollback. In-memory environments may serialize live state; browser/container backends may retain only reset arguments, making restoration valid at episode boundaries. This is relevant to enterprise evaluation and RL: a resettable sandbox can use replayed initial conditions, but a live account with irreversible effects does not meet the paper's assumptions. [PDF pp. 22, 41](https://arxiv.org/pdf/2608.19880v1#page=22)

### EnvRigger and the learning loop

1. Collect five baseline policy rollouts on a training task.
2. Diagnose weaknesses and choose whether to simplify or make the task harder. Both successes and failures inform this choice.
3. Emit a candidate action-replay list and/or Python interaction hooks. The number of components is not capped.
4. Evaluate the candidate using five fresh rollouts. Use aggregate success, failure categories and timeout counts to accept, reject or refine; allow at most five write/validate rounds. A rejected instance can yield no component.
5. Extract reusable skills from the resulting experience, or use adapted environments for RL. In the scaling study, later environments target the policy with its accumulated skills.

This is an LLM-guided acceptance process based on a small rollout sample, not a proof of solvability or causal diagnosis. Its operating mechanism and externally supplied objective are fixed. Generated code runs in an episode subprocess for fault isolation; that description alone does not establish a security boundary. [PDF pp. 6-8, 19, 23, 26](https://arxiv.org/pdf/2608.19880v1#page=19)

### Skill-learning protocol

Designer, policy and skill extractor use the same backbone: Gemini-3.1-Flash-Lite on ALFWorld/WebArena and Gemini-3.5-Flash elsewhere. ReasoningBank-style extraction/retrieval is held constant. Each test instance is attempted once; reported main-table results are means over three independent runs with standard deviations. Training and testing use disjoint episodes; **test environments are original and unreshaped**. [PDF pp. 8-9, 25](https://arxiv.org/pdf/2608.19880v1#page=25)

| Benchmark | Training/adaptation corpus | Evaluation as reported |
|---|---|---|
| ALFWorld | 100 standard training tasks | Remaining held-out tasks; official seen/unseen configurations |
| WebArena | 20 tasks per subdomain | Remaining tasks |
| SWE-bench | 100 Lite tasks | 407 Verified issues not in Lite |
| OfficeQA | 50 official training tasks | 172 official test tasks |
| SpreadsheetBench | 100 of 400 verified tasks | 299 tasks / 897 instances |

Table 7 does not account explicitly for the one-task difference between 400 minus 100 and 299; preserve the reported denominator rather than silently changing it. Spreadsheet Pass@1 aggregates base tasks, whereas Mean Score averages instances. Baselines match seed tasks, environment counts, model and extraction/retrieval pipeline; this does **not** imply equal total tokens or wall time. [PDF p. 25](https://arxiv.org/pdf/2608.19880v1#page=25)

## 4. Key Results and Benchmarks

### Skills evaluated on untouched tasks

Values below compare skills from original environments with skills from adapted environments. Differences in success metrics are percentage points. [PDF Tables 2-3, p. 9](https://arxiv.org/pdf/2608.19880v1#page=9)

| Metric | Original environments | EnvHarness | Difference |
|---|---:|---:|---:|
| ALFWorld average success | 62.4 ± 3.4 | 68.3 ± 1.3 | +5.9 |
| ALFWorld OOD success | 61.4 ± 4.3 | 70.4 ± 2.3 | +9.0 |
| WebArena average success | 38.5 ± 3.1 | 41.6 ± 1.8 | +3.1 |
| SWE-bench Verified success | 49.88 ± 2.59 | 52.58 ± 2.72 | +2.70 |
| SWE-bench average steps | 55.01 ± 1.69 | 49.61 ± 2.49 | -5.40 steps |
| OfficeQA EM | 54.40 ± 1.84 | 56.20 ± 2.34 | +1.80 |
| OfficeQA F1 | 55.77 ± 1.59 | 57.73 ± 2.29 | +1.96 |
| SpreadsheetBench Pass@1 | 45.88 ± 1.19 | 49.15 ± 0.36 | +3.27 |

The headline 9.0-point gain is ALFWorld OOD, not an average across benchmarks. The 9.8% step reduction is `(55.01 - 49.61) / 55.01` on SWE-bench, relative to original-environment skills; relative to no skills (53.58 steps), the reduction is about 7.4%. Table 3 labels the step improvement +5.40 in the beneficial direction; the signed change is -5.40. Standard deviations are not confidence intervals or significance tests.

### RL is useful but does not improve every split

Qwen3-8B-base is trained with GRPO separately on original versus adapted environments. ALFWorld In-Dist rises **81.4 → 87.9**, OOD falls **89.6 → 88.8**, and the average rises **85.5 → 88.4**. WebShop score rises **75.6 → 79.2** and success **66.0 → 67.4**. The 6.5-point maximum is ALFWorld In-Dist. Calling the 0.8-point OOD decline statistically negligible is unsupported by a reported uncertainty analysis. [PDF Table 4, p. 10](https://arxiv.org/pdf/2608.19880v1#page=10)

The stated recipe uses 8 H100s, vLLM, FSDP/offloading/checkpointing, 4096 prompt tokens, 512 response tokens, 50-step episodes, temperature 0.4, invalid-action penalty 0.1, and seed 0. Appendix F reports 150 epochs/steps, global batch 16 and PPO minibatch 256; effective batching and the epoch/step equivalence should be reconciled with runnable configuration before reproduction. Table 4 supplies no multi-seed variance. It also does not isolate whether the environment pool is regenerated online at each policy update. [PDF pp. 26-27](https://arxiv.org/pdf/2608.19880v1#page=26)

### Scaling, task transfer, and chaining

- **Iterative skills:** at 300 environments and 15 accumulated skills, SWE success reaches 54.79 versus 52.13 for original environments and 50.37 for SWE-smith. Each 50-environment batch adds a bank; environment count/retrieval are matched, not necessarily end-to-end compute. Some round-three tasks exhaust the candidate budget without accepted changes, limiting an unqualified compounding claim. [PDF pp. 11, 31-32](https://arxiv.org/pdf/2608.19880v1#page=11)
- **Across models:** SWE gains over original-environment skills are 3.2 points on Flash-Lite, 3.7 on Qwen3.6-27B, 2.7 on Flash and 3.2 on Sonnet 4.6. Each setting uses its own matching designer/policy model. This demonstrates applicability of the pipeline across models, not reuse of one frozen skill bank or wrapper set across model families. Average steps increase for three of the four adapted-vs-original comparisons; efficiency is model-dependent. [PDF pp. 11-12, 33-34](https://arxiv.org/pdf/2608.19880v1#page=34)
- **Held-out task types:** ALFWorld leave-one-type-out average success rises 60.6 → 63.7; four types improve, one ties and heat declines 61.1 → 52.4 (-8.7 points). This narrows universal transfer claims. [PDF Table 10, p. 35](https://arxiv.org/pdf/2608.19880v1#page=35)
- **Chain:** independently paired training tasks yield skills tested on standard single-environment SWE tasks. Chain-only gives 49.63% success / 41.96 steps; combining Chain and Stage/Contract skills gives 54.30% / 43.12. The main Stage/Contract result is 52.58% / 49.61. This supports complementary skill sources, but not verified autonomous generation of semantically linked cross-domain workflows. [PDF pp. 8, 10-11, 33](https://arxiv.org/pdf/2608.19880v1#page=10)
- **Objective targeting:** on 100 ALFWorld tasks, measured with ten rollouts each, the fraction within a success band [0.4, 0.6] rises 6% → 80%; a successful-episode step band [25, 35] rises 18% → 53%. Band occupancy is not held-out task accuracy or a downstream-learning guarantee. [PDF Table 12, p. 36](https://arxiv.org/pdf/2608.19880v1#page=36)

## 5. Limitations and Future Work

**Compute matching:** estimated ALFWorld totals are 228.0M tokens for EnvHarness versus 64.2M for GenEnv (about 3.55×); WebArena totals are 137.3M versus VeriEnv's 137.8M. The kinds of rollout differ (real execution versus GenEnv's simulated interaction), so neither equal environment counts nor lower deployment steps establishes uniform training-cost efficiency. [PDF p. 35](https://arxiv.org/pdf/2608.19880v1#page=35)

**Reset and verification assumptions:** deterministic replay and restorable backends are prerequisites. Reusing a scorer preserves its implementation, not its completeness, absence of leakage, or all task semantics under arbitrary perturbations. These latter distinctions are this note's interpretation of the interface contract and examples. Appendix G includes response manipulation and source/test-file edits through ordinary actions; backend code staying fixed does not mean every task artifact or observation is immutable. Fresh rollout gates remain important. [PDF pp. 6, 23, 29-32, 40-41](https://arxiv.org/pdf/2608.19880v1#page=40)

**Scope of composition:** the interface and Appendix D illustrate branching/interleaving control flow, while experiments use serial conjunction and Appendix H/I explicitly lack a verified semantically shared composite objective. Do not turn expressible control flow into demonstrated arbitrary workflow verification. [PDF pp. 23-25, 41](https://arxiv.org/pdf/2608.19880v1#page=41)

**Attribution:** there is no full matched-compute factorial isolation of diagnosis, state replay, response shaping, candidate selection and skill extraction. Five validation rollouts make acceptance noisy. The unchanged designer procedure is not a learned or self-rewritten meta-improver; stronger across-task skill and cross-model portability require additional controls. Current observations/actions are textual, including the browser adapter. [PDF pp. 8, 19, 26, 35, 41](https://arxiv.org/pdf/2608.19880v1#page=19)

## 6. Related Work

Paper page: [[huang-2026-envharness-awakening-static-worlds-for]]. Synthesis: [[overviews/self-improving-llm-agents]] and [[concepts/verifier-preserving-environment-adaptation]]. The paper adds environment adaptation as an experimental axis beside agent-side harness, skill and weight changes. The existing [[questions/does-a-modifiable-meta-procedure-improve-skill-library-co-training]] remains unanswered: EnvRigger has a fixed mechanism, and its skill extraction and RL experiments do not jointly train a self-editable meta-procedure with a skill-editor/reasoner pair.

## 7. Glossary

| Term | Meaning and qualification |
|---|---|
| EnvHarness | Ordered environment wrappers around a native runtime adapter |
| EnvRigger | Fixed observe/diagnose/write/validate designer loop |
| Stage | Reachable start-state change via post-reset action replay |
| Contract | Action, response and observation transformations |
| Chain | Evaluated as serial tasks with conjunctive native verdicts |
| Unreshaped evaluation | Testing on original task interfaces rather than training perturbations |
| Episode-boundary restoration | Recreating a fresh episode from reset arguments; not arbitrary mid-episode rollback |
