---
title: "HarnessForge: Joint Harness and Policy Evolution for Adaptive Agent Systems"
authors: "Mingju Chen; Can Lv; Guibin Zhang; Heng Chang; Shiji Zhou"
year: 2026
doi: "arXiv:2606.01779"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2606.01779v1"
pdf_pages: 25
pdf_sha256: "3d269c0a0d8a1097b790c6df788cf8ef1d41d2d3e734e4347266caeb30fc6fc7"
---

## One-line Summary

A fixed meta-agent evolves executable planning/action/memory harnesses together with independent lineage-specific LoRA policies. Pair compatibility and interface-adapted transfer are supported, but the meta-editor itself does not learn.

## 1. Document Information

Exact [25-page PDF](../papers/chen-2026-harnessforge-joint-harness-and-policy.pdf), version 2606.01779v1, hash-matched to September 14 exact-PDF review. Retrieved December 30; layout extraction and Table 1/3 rechecked. No experiments reproduced.

## 2. Key Contributions

- Crosses executable-harness evolution with lineage-specific policy fine-tuning, using successful selection trajectories for policy adaptation rather than a separate rollout-collection stage.
- Selects candidate pairs on performance, token and latency objectives; the parent reasoning policy is independently materialized per child.
- Measures matched and mismatched harness/policy combinations. [PDF §§3–4, pp. 3–7](https://arxiv.org/pdf/2606.01779v1#page=4)

## 3. Methodology and Architecture

The unit of optimization is an executable planning/action/memory harness paired with a lineage-specific LoRA-adapted reasoner. A fixed GPT-5.5 meta-agent diagnoses failures, retrieves fault-relevant Pareto-competitive archive examples, produces an improvement brief, and generates constrained executable children. The meta-operator is not trained or self-rewriting. Tool schemas, builder interfaces and smoke tests constrain children; at most three repair attempts precede rejection. The runner, evaluator, data and backend are preserved. [PDF §§3.1-3.4, pp. 3-5; Appendix C, pp. 15-18](https://arxiv.org/pdf/2606.01779v1#page=4)

Three rounds propose eight children and retain two through two 200-task half-selection stages within roughly 1,200-task round batches. Objectives are performance, negative tokens and negative latency; task performance breaks ties. Remaining tasks evaluate survivors. Each child receives an independent materialized parent policy and its own adapter, avoiding shared trainable parameters between siblings. Successful selection rollouts supply step-level SFT without a separate environment-collection phase. Default rank/alpha/dropout is 8/16/0.05; one epoch at 2e-6. Training and proposer costs still exist. [PDF pp. 15, 18-20](https://arxiv.org/pdf/2606.01779v1#page=18)

Qwen3-4B and Qwen3-8B are evaluated on five datasets in four families: ToolHop, SearchQA (HotpotQA/2Wiki), TMDB and API-Bank. The 3,800-task training pool includes 2,000 EnvScaler-RL, 800 ToolHop and 1,000 offline QA tasks. The paper specifies disjoint test IDs and normalized-instruction deduplication. ToolHop/TMDB/API-Bank tests have 195/100/114 examples. SearchQA uses token F1, not success accuracy. TMDB/API-Bank reuse ToolHop-evolved structure after replacing tools, schemas, wrappers and constraints, so this is **interface-adapted transfer**, not unchanged plug-and-play reuse or learned-editor transfer. [PDF Appendix B/E, pp. 12-14, 20-21](https://arxiv.org/pdf/2606.01779v1#page=20)

## 4. Key Results and Benchmarks

Table 1: 4B ToolHop correctness 52.82 versus strongest baseline 49.74; TMDB success 76 versus 64; API-Bank success 77.19 versus 72.81. The headline 12% gain is **12 percentage points**. The reported +3.56 mean uses per-metric strongest comparators, not one common baseline. Gains are not universal: 4B 2Wiki F1 is 42.00 versus 43.33, and 8B ToolHop path score is 74.05 versus 75.62. [PDF p. 6](https://arxiv.org/pdf/2606.01779v1#page=6)

At round three, removing harness/policy evolution lowers 4B ToolHop from 52.82 to 46.67/50.26 and SearchQA from 42 to 37/39. API-Bank's final matched pair reaches 77.19; the reported average is 71.93 for its final harness with earlier policies and 71.06 for its final policy with earlier harnesses. These support pair-specific benefits, not universal diagonal dominance. [PDF pp. 6-7](https://arxiv.org/pdf/2606.01779v1#page=7)

The separate objective experiment gives ToolHop 50.77 SFT, 52.31 GRPO and 51.28 RLOO using 12K versus 45.6K rollouts. Do not replace Table 1's main-run value with Table 3's separate setting. Rollout accounting excludes proposer-generation overhead; it is not all-in dollar/compute cost. [PDF pp. 8, 20](https://arxiv.org/pdf/2606.01779v1#page=8)

## 5. Limitations and Future Work

Only one small-model family and three rounds; no repeated-search confidence intervals in the main table. Diagnostic categories do not establish causal attribution. Table 8 lists KL coefficient 0.01 while nearby GRPO prose says 1e-3, and the listed learning-rate sweep does not contain the 2e-6 default. SearchQA's evaluation F1 differs from its RL exact/substring reward. These need run-configuration reconciliation. [PDF pp. 9, 22](https://arxiv.org/pdf/2606.01779v1#page=22)

The PDF supplies [official code](https://github.com/mingju-c/HarnessForge). HEAD verified September 14: 05b3ecadb3c9a7a938f75129ea22b8f2b36cf289. Its [README](https://github.com/mingju-c/HarnessForge/blob/05b3ecadb3c9a7a938f75129ea22b8f2b36cf289/README.md) describes harness bundles, prompts, runners and policy manifests but says large checkpoints are not committed. This operational audit is narrower than Appendix F's release claim and belongs outside paper-grounded wiki evidence. No result replay was verified.

## 6. Related Work

Compare [[self-improving-agents/yu-2026-co-evolving-harnesses-and-models]], [[self-improving-agents/feng-2026-coskill-joint-reinforcement]] and [[concepts/procedural-self-improvement]]. Stronger evidence for measuring compatibility; does not establish learned-editor transfer or answer the meta-procedure co-training question.

## 7. Glossary

- Lineage-specific adapter: independently trained LoRA weights carried with a harness.
- Interface-adapted transfer: reuse of structure after replacing environment-specific tool interfaces.
