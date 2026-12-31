---
title: "What Carries Forward After Failure? Budgeted Recursive Self-Improvement in Embodied Agents"
authors: "Hanbo Ma; Xuanlu Zhao; Zezhi Tang; Zhongguo Li; Zhengtao Ding"
year: 2026
doi: "arXiv:2612.08379"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-31"
arxiv_version: "2612.08379v1"
pdf_pages: 30
pdf_sha256: "bca7a012bbb853b2d05fa5cf665818931691e21800c7201e1944eafe432c465c"
---

## One-line Summary

EmbRSI-Bench separates verified current-plan repair, persistent executor edits, acquisition of an improved improver and subsequent use under a common budget.

## 1. Document Information

Exact [30-page pinned PDF](../papers/ma-2026-what-carries-forward-after-failure.pdf), 2612.08379v1, retrieved 2026-12-31; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. No dedicated public code link verified.

## 2. Key Contributions

Pairs continuations from the same failed state, charges the branch for evidence and execution, uses fixed-recipient improver swaps, and tracks accepted changes, first use and retention. PGR is shared deterministic precondition-and-goal repair; PRISM-RSI routes paid diagnosis and persistent edits. [PDF pp. 2–6](https://arxiv.org/pdf/2612.08379v1#page=2).

## 3. Methodology and Architecture

Protocol supplies reset, task actions, observations, device-specific verifier and held-out/old-task tests. Current experiments operate on replayed manipulation and a scripted workcell; four frozen adapters and 15 checkpoints are compared. PGR tests candidate repairs against original execution cap with metered symbolic checks; native success differs from strict success. Learned acquisition and lower edit rules are compared under matched contracts separately from model donor transplants. [PDF pp. 3–8, 17–19](https://arxiv.org/pdf/2612.08379v1#page=3).

## 4. Key Results and Benchmarks

- Across 5,400 matched plans (15 checkpoints × 360 tasks), strict success 225→1,036, +15.02 pp (95% interval 13.11–16.81), with no extra model calls but additional symbolic checks. Native gains differ. [Table 4 and Table 19, PDF pp. 8, 25](https://arxiv.org/pdf/2612.08379v1#page=8)
- Zero of 216 prospective donor streams acquired a distinct late improver; early and late arms use the same M0. Deduplicated receiver workflows differ from crossed exposures; no version contrast, not evidence of zero effect between distinct improvers. Selected scripted donors improve later passes at cost of old-skill loss. Cached immediate-proposal workcell P-first adds 29 completions and saves 316 steps relative to learned selector. [PDF pp. 7–8, 28](https://arxiv.org/pdf/2612.08379v1#page=28).

## 5. Limitations and Future Work

No physical robotic deployment. Model development gate kept the six-arm holdout unopened; routing results apply to scripted contract, not general LLM agent behavior. Original contract gain interval reaches zero. More reliable proposal interface and distinct versions, protected old/new tasks and independently verified first-use effects required. [PDF p. 8](https://arxiv.org/pdf/2612.08379v1#page=8).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Narrows second-order RSI evidence: measure proposal, accepted distinct version, use and independent benefit separately before attributing transfer; shared repair can be valuable without learning a better improver. Compare AIDE² and Skill∞. [Pinned paper](https://arxiv.org/pdf/2612.08379v1).

## 7. Glossary

- PGR: precondition-and-goal repair.
- Improver swap: change only the revision generator on a fixed receiving executor.
