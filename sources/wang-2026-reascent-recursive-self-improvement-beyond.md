---
title: "ReAscent: Recursive Self-Improvement Beyond Reinforcement Learning Plateaus"
authors: "Guanyu Wang; Xu Chu"
year: 2026
doi: "arXiv:2612.45062"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-31"
arxiv_version: "2612.45062v1"
pdf_pages: 14
pdf_sha256: "536df553da0aafd174bb007cde6312fbd107355fbbe88c75255d6adbe8ffb0b5"
---

## One-line Summary

Alternate on-policy distillation into the original pretrained checkpoint with reinforcement learning to restore acquisition relative to forgetting after a prior RL plateau.

## 1. Document Information

Exact [14-page pinned PDF](../papers/wang-2026-reascent-recursive-self-improvement-beyond.pdf), 2612.45062v1, retrieved 2026-12-31; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. No dedicated public implementation link verified.

## 2. Key Contributions

Defines learning state as acquired minus forgotten task success over an RL window; resets the student to original pretrained weights, distills previous teacher on student rollouts, then resumes GRPO to obtain the next teacher. This is weight-level recursion without new data, not an editable outer learning algorithm. [PDF pp. 2–5](https://arxiv.org/pdf/2612.45062v1#page=3).

## 3. Methodology and Architecture

Full-parameter Qwen3.5-9B training on six reasoning datasets with fixed task-specific training data and verifiers. Each stage uses eight H200s, Adam LR 1e-6, OPD sampled reverse KL with four rollouts, GRPO eight; compare continued GRPO and SFT transfer in controlled first-round windows. [PDF pp. 5–7](https://arxiv.org/pdf/2612.45062v1#page=5).

## 4. Key Results and Benchmarks

- Table 2 reports initial teacher vs best GRPO checkpoint across subsequent rounds, macro accuracy 80.12→83.32 (+3.20 pp); MedXpertQA 39.39→44.18, TACO 75.89→80.16. Not monotonically improving or a uniformly fixed-round comparison. [PDF p. 6](https://arxiv.org/pdf/2612.45062v1#page=6)
- Matched additional GRPO epochs: MedXpertQA direct 39.39→39.17 vs reset 40.26→41.57; FinRAG direct 93.35→91.80 vs reset 93.10→95.40. OPD exceeds SFT over three rounds on FinRAG. [Table 3–4, PDF p. 7](https://arxiv.org/pdf/2612.45062v1#page=7).

## 5. Limitations and Future Work

OPD itself costs sampling and teacher supervision; equal added RL epochs are not equal full compute. Best-across-round selection and domain-specific datasets do not establish cross-domain transfer or improved future improver; need untouched final readout and cost-matched reset control. Timing of reset and teacher selection remain open. [PDF p. 9](https://arxiv.org/pdf/2612.45062v1#page=9).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Extends model-training loop comparison with acquisition/forgetting measurement; distinguish improvement in a fixed task from improvement of the update process and count all distillation costs. Compare MemDist and Do Better Answers Make Better Learners. [Pinned paper](https://arxiv.org/pdf/2612.45062v1).

## 7. Glossary

- OPD: on-policy distillation from teacher logits on student-generated trajectories.
- Learning state: gained minus lost successes over a training window.
