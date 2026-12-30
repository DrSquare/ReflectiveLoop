---
title: "EnvHarness: Awakening Static Worlds for Agent Learning"
authors: "Chengsong Huang et al."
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

## Summary

EnvHarness makes an existing resettable environment a policy-conditioned source of training experience. It changes initial conditions and interaction surfaces through wrappers; the native backend and task scorer are retained. EnvRigger diagnoses traces and validates generated wrappers, then agents improve through extracted skills or a separate RL training protocol. This evolves the experience source, while the designer's improvement procedure remains fixed. [PDF pp. 4-8, 19](https://arxiv.org/pdf/2608.19880v1#page=6)

## Key Contributions

- A common interface for reachable state preparation (**Stage**), action/response/observation transformations (**Contract**), and task composition (**Chain**).
- Black-box policy diagnosis with five baseline rollouts, five fresh rollouts per candidate, and at most five revision rounds. Whole candidate sets pass or fail together.
- Held-out evaluation on untouched tasks after learning from adapted training environments; separate tests of skill learning, RL, iterative skill accumulation, and model-specific application across four backbones.

The main autonomous skill pipeline uses Stage and Contract; Chain is separately constructed and evaluated. [PDF pp. 5-8, 26](https://arxiv.org/pdf/2608.19880v1#page=8)

## Methodology and Architecture

Adapters expose reset/step plus observation, evaluation, a data-only state view, and persistence. Wrappers nest through the same interface, with noncommutative order. Stage replays actions after reset; Contract intercepts actions and returned information; serial Chain shares a budget, starts the second environment lazily and combines the two native success verdicts. [PDF pp. 5-6, 21-23](https://arxiv.org/pdf/2608.19880v1#page=23)

Deterministic reset supports repeated validation of prepared states. Heavy runtimes may restore only at episode boundaries by rerunning reset arguments; this is not arbitrary state rollback and excludes non-resettable live accounts. A native scorer remains fixed, but the wrappers can alter information and task artifacts through ordinary actions, so verifier reuse alone does not certify all generated experience. [PDF pp. 6, 22-23, 40-41](https://arxiv.org/pdf/2608.19880v1#page=41)

In skill learning, designer, extractor and policy use the same model. Baselines match training seeds, environment counts and extraction/retrieval, and tests attempt original held-out instances once. Main results average three runs with standard deviations. SWE uses 100 Lite training tasks and 407 nonoverlapping Verified test issues; all benchmark splits are documented in the [source note](../../sources/huang-2026-envharness-awakening-static-worlds-for.md). [PDF pp. 8-9, 25](https://arxiv.org/pdf/2608.19880v1#page=25)

## Results

| Evaluation | Original-environment learning → EnvHarness learning |
|---|---|
| ALFWorld skill success | Average 62.4 → 68.3%; OOD 61.4 → 70.4% |
| WebArena skill success | Average 38.5 → 41.6% |
| SWE-bench skill success / steps | 49.88 → 52.58%; 55.01 → 49.61 steps |
| OfficeQA skills | EM 54.40 → 56.20; F1 55.77 → 57.73 |
| SpreadsheetBench skills | Pass@1 45.88 → 49.15% |
| Qwen3-8B GRPO on ALFWorld | In-Dist 81.4 → 87.9%; OOD 89.6 → 88.8%; average 85.5 → 88.4% |
| Qwen3-8B GRPO on WebShop | Score 75.6 → 79.2; success 66.0 → 67.4% |

[PDF Tables 2-4, pp. 9-10](https://arxiv.org/pdf/2608.19880v1#page=9). The headline +9.0 points is the skill-learning ALFWorld OOD result. The 9.8% reduction is SWE execution steps versus original-environment skills, not a reduction in total adaptation/training compute. The RL OOD decline has no supplied multi-seed uncertainty estimate.

At 300 environments, iterative SWE skill accumulation reaches 54.79% versus 52.13% from original environments and 50.37% from SWE-smith. Across four separately adapted backbones, EnvHarness skill gains are 2.7-3.7 points over original-environment skills; this is pipeline applicability, not transfer of a frozen bank between models. ALFWorld leave-one-type-out improves 3.1 points on average but loses 8.7 points on heat. [PDF pp. 11, 34-35](https://arxiv.org/pdf/2608.19880v1#page=35)

Separately induced Chain skills yield 49.63% SWE success / 41.96 steps. Combining them with Stage/Contract skills gives 54.30% / 43.12, evaluated on ordinary single-environment tasks. This does not establish autonomous semantic workflow composition. [PDF pp. 10-11, 41](https://arxiv.org/pdf/2608.19880v1#page=10)

## Limitations

- Estimated ALFWorld token cost is 228.0M versus GenEnv's 64.2M; WebArena costs are close to VeriEnv (137.3M versus 137.8M). Environment-count matching is not all-in compute matching. [PDF p. 35](https://arxiv.org/pdf/2608.19880v1#page=35)
- A five-rollout acceptance gate is fallible; a fixed scorer does not guarantee solvable or semantically faithful perturbations. Component contributions and diagnosis quality lack full factorial isolation. [PDF pp. 19, 26, 40-41](https://arxiv.org/pdf/2608.19880v1#page=26)
- Resettable text interfaces and benchmark adapters are prerequisites. Rich branching/interleaving is illustrated as control flow, but demonstrated composite verification is serial conjunction. [PDF pp. 21-25, 41](https://arxiv.org/pdf/2608.19880v1#page=41)
- Preserve reported protocol ambiguities: SpreadsheetBench's 100 training plus 299 test tasks do not exhaust the stated 400; RL batching/epoch descriptions need reconciliation before reproduction. No experiment was reproduced here. [PDF pp. 25-27](https://arxiv.org/pdf/2608.19880v1#page=25)

## Related Papers

[[overviews/self-improving-llm-agents]] adds this environment-side adaptation axis alongside the existing agent-side mechanisms. [[concepts/verifier-preserving-environment-adaptation]] captures reset, evaluation and composition boundaries. The [[questions/does-a-modifiable-meta-procedure-improve-skill-library-co-training]] question stays open; changing training experience is a useful control, not evidence of self-editing the improver.

Official code, linked by the paper: [google-research/envharness](https://github.com/google-research/envharness). Full methods, uncertainties and provenance: [source note](../../sources/huang-2026-envharness-awakening-static-worlds-for.md).
