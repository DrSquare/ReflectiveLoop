---
title: "MemDist: Memory-Guided Self-Distillation for Recursive Agentic Post-Training"
authors: "Shengtao Zhang; Jiaqian Wang; Ruiwen Zhou; Haokai Zhang; Zimeng Chen; Junwei Liao; Wenjun Xiong; Haoting Shi; Albert Meng; Bingning Wang; Weinan Zhang; Jun Wang; Ying Wen; Muning Wen"
year: 2026
doi: "arXiv:2612.44208"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2612.44208v1"
pdf_pages: 38
pdf_sha256: "3a3277fcc491846be858bbc2f1af2b479ac6463e833d881706d16b3a27c4d4c0"
---

## One-line Summary

Memory-guided rollouts from a frozen parent become supervision only when they improve on that parent; removing retrieval context during offline SFT internalizes successful experience, and validation gates replacement.

## 1. Document Information

[Exact PDF](../papers/zhang-2026-memdist-memory-guided-self-distillation.pdf), version 2612.44208v1; 38 pages and 1,217,027 bytes. Exact bytes retrieved December 30 and Poppler layout text extracted. Review covers the central method, empirical protocol, result tables and limitations; no independent experiment reproduced. No official implementation URL verified from paper during this pass.

## 2. Key Contributions

The method connects retrieval-based agent improvement to iterative weight updates without external teacher weights. The teacher is the parent plus a memory snapshot; the student does not receive the memory at inference. It filters for advantage rather than simply successful trajectories, separating discovery, selection and distillation. [PDF pp. 1, 5–8](https://arxiv.org/pdf/2612.44208v1#page=6)

## 3. Methodology and Architecture

During discovery, the system accumulates experience from training tasks and keeps the first read-only memory snapshot closing a specified fraction of the parent-to-ceiling validation gap. If no snapshot qualifies, training is skipped. On each task the unaided parent produces one reference return; up to K teacher attempts seek the first valid trajectory exceeding it and a task threshold. Validity requires actual memory use and at least one supervisable action. The student learns the selected trajectory via offline SFT with retrieved memories stripped, using scheduled validation checks; first checkpoint satisfying a relative gap-closure criterion replaces the parent, otherwise retain the parent. Carry memory forward and draw new data. The teacher and student are gated using the same validation set; this is optimizer-exposed, not untouched test. [Algorithm and equations, PDF pp. 5–8](https://arxiv.org/pdf/2612.44208v1#page=6)

Four interactive benchmarks (ALFWorld, WebShop, ScienceWorld, AutomationBench), three Qwen3.5 backbones (9B, 27B, 35B-A3B), full task-completion success rate. Baselines include fixed-weight MemP/MemRL; RFT/ReSTEM; GRPO and memory-assisted distillation such as SEED. Table 1 reports mean and standard deviation over three evaluation runs and GPU-hours to selected checkpoint, not independent end-to-end training seeds. [PDF pp. 8–9](https://arxiv.org/pdf/2612.44208v1#page=9)

## 4. Key Results and Benchmarks

- Across three backbone-level averages, reported improvement over strongest baseline is 7.9–9.9 percentage points; 22/24 GRPO/SEED comparisons improve test success, 21/24 lower GPU-hours, 19/24 both. Total GPU-hours across benchmarks are 50–74% lower than GRPO, 61–76% lower than SEED, not always cheaper: WebShop-9B costs more than either. [PDF pp. 3, 9–10](https://arxiv.org/pdf/2612.44208v1#page=10)
- ALFWorld-9B full training first improvement reaches 87.06±3.37 test success vs first success 81.59±0.86 and first attempt 81.84±2.28, with 3.30M vs 5.29M/7.32M tokens. With the same frozen teacher and 3.29M supervised tokens, first improvement 76.87±2.24 vs first success 75.87±2.15 and all attempts 66.92±2.15. The matched budget ablation is narrower and the advantage over first success is only one point. [Table 3, PDF p. 12](https://arxiv.org/pdf/2612.44208v1#page=12)
- Across 38 **accepted** updates, teacher validation increase averages 8.7 points and student 14.3; conditional on acceptance, not an unconditional guarantee. [PDF p. 12](https://arxiv.org/pdf/2612.44208v1#page=12)

## 5. Limitations and Future Work

Needs verifiable returns, validation data and repeatable interactive benchmarks. On partial-credit tasks higher reward need not yield more completed tasks; acceptance based on validation reuse is selection, not independent replication. The theoretical teacher/student condition is not a universal monotonic improvement result. No direct evidence of learning the memory-writing algorithm or optimizing the improver itself. [PDF pp. 7–8, 12–14](https://arxiv.org/pdf/2612.44208v1#page=14)

## 6. Related Work

[[self-improving-agents/yu-2026-co-evolving-harnesses-and-models]] emphasizes student-specific trajectories; [[self-improving-agents/gao-2026-experience-funnel-a-state-policy]] also links state and policy adaptation. Here memory supplies privileged context, but filtering and validation are fixed procedures. [[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]].

## 7. Glossary

- Advantage trajectory: a valid memory-assisted rollout exceeding the unaided parent return and a minimum threshold.
- Recursive agentic post-training: repeat validated memory-guided SFT updates, with accepted student as next parent.
