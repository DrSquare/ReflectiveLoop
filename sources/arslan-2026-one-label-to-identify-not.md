---
title: "One Label to Identify, Not to Supervise: Escaping Majority Lock-in in Label-Free Self-Improvement"
authors: "Paul-Peter Arslan"
year: 2026
doi: "arXiv:2612.37014"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-02"
arxiv_version: "2612.37014v1"
pdf_pages: 25
pdf_sha256: "0b883ca50374d560242f562ba48cf9a40e8dfe5446133b1e5706b03d5e532af1"
---

## One-line Summary

Diagnose-Then-Repair uses a small label budget to identify a task-wide candidate procedure rather than directly supervise a single example, correcting shared majority errors in structured tasks.

## 1. Document Information

Exact [25-page pinned PDF](../papers/arslan-2026-one-label-to-identify-not.pdf), 2612.37014v1, retrieved 2027-01-02; SHA-256 in manifest. All pages have text; key result pages checked visually. No benchmark reproduced. Paper reports frozen plans in repository but no accessible implementation link verified.

## 2. Key Contributions

A worst-case indistinguishability argument shows model-only feedback cannot generally resolve shared systematic errors. Discover transformation laws from model answers; use candidate procedures and ask a discriminating label where they disagree, then filter rewards based on identified wrong procedures. [PDF pp. 1–3](https://arxiv.org/pdf/2612.37014v1#page=3).

## 3. Methodology and Architecture

Screen 12 open models across 13 task families, 21 of 156 cells show wrong-majority interpretable errors while correct answer still sampled. Main 14 error cells use GRPO/LoRA rank16, 8 samples, 16 problems per step, 150 steps, three shared-seed runs per cell. DTR tests affine relations on split probes and chooses label at max disagreement; falls back to vote if all candidates refuted. [PDF pp. 1, 3–4](https://arxiv.org/pdf/2612.37014v1#page=4).

## 4. Key Results and Benchmarks

- Main 14 cells: DTR escapes on all 42 runs, vote and both supervised single-label uses remain near zero in 13/14 cells. Core Phi-4 AIW 1.000 vs 0.000 vote, OLMo-2-7B between counting 1.000 vs 0.000, Qwen2.5-7B days 0.972 vs 0.017; AIW has training/evaluation overlap. [Table 1, PDF p. 5](https://arxiv.org/pdf/2612.37014v1#page=5).
- Model-written procedure extension on temporal and letter-counting tasks escapes 6/7 cells vs none for controls; held-out official backward temporal items accuracy .740/.800/.393 vs vote .120/.067/.033; long-gap forward items all methods <=.26. [PDF pp. 6, 22–23](https://arxiv.org/pdf/2612.37014v1#page=22).

## 5. Limitations and Future Work

Structured task families and selected error cells, many main evaluation items overlap training. Correct procedure must be proposed and correct responses sampled; one model failed to explore on letter counting. DTR uses 1.31–1.35x vote generations in main study; additional exploratory budget controls are not general proof. Limited transfer beyond known task distribution, not fully label-free. [PDF pp. 4, 6–7, 22](https://arxiv.org/pdf/2612.37014v1#page=7).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/murphy-2026-model-discovery-agent-llm-assisted]].

A few external labels can identify a reusable task-specific reward procedure rather than directly correcting isolated outputs. This parallels active experimental disambiguation in Model Discovery Agent; neither demonstrates universally valid self-generated rewards.

## 7. Glossary

- DTR: Diagnose-Then-Repair.
- Majority lock-in: incorrect plurality reinforced by self-reward.
