---
title: "Robust-RSI: Fault Repair in Autonomous Model Training for Recursive Self-Improvement"
authors: "Zeyi Chen; Enqi Cai; Weifan Yu; Zihan Ding; Lejun Zhang; Xianyang Liu; Zihan Guo; Fan Yang; Qian Feng; Guanchu Wang; Guang Chen; Weinan Zhang; Xia Hu; Shangding Gu"
year: 2026
doi: "arXiv:2612.50976"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-01"
arxiv_version: "2612.50976v1"
pdf_pages: 20
pdf_sha256: "22db806c3994b50899b836d077612d1d0ddb25eb324493a662a0de402b92dae2"
---

## One-line Summary

Model scores can improve while inherited training pipelines retain or reintroduce faults; independent behavioral probes expose lost repairs across trial histories.

## 1. Document Information

Exact [20-page pinned PDF](../papers/chen-2026-robust-rsi-fault-repair-in.pdf), 2612.50976v1, retrieved 2027-01-01; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. Paper-linked [benchmark code](https://github.com/SAIL-Research-Lab/Robust-RSI) returned HTTP 200; implementation not audited.

## 2. Key Contributions

116 executable post-training workspaces across SFT, DPO, GRPO and OPD; separate hidden computational-behavior probes from sealed held-out model performance. Probes accept equivalent repairs and reject superficial patches, rather than enforcing one implementation. [PDF pp. 3–4](https://arxiv.org/pdf/2612.50976v1#page=4).

## 3. Methodology and Architecture

Three agent systems see identical initial pipeline and instructions without known fault count; diagnostic track 116 workspaces (100 faulted,16 intact), iterative track 36 (16 intact,20 ten-fault). Compare direct submission with initial feedback, one trial and up to ten trials. Trials carry pipeline edits forward but retrain from same initialization; agents see development scores/logs, not hidden verification or test. Pipeline pass requires all injected faults repaired and initially passing checks preserved; repair rate is per fault. [PDF pp. 3–5, 15–18](https://arxiv.org/pdf/2612.50976v1#page=5).

## 4. Key Results and Benchmarks

- On same 20 ten-fault workspaces across systems, direct-submission to ten-trial budget raises mean held-out score 32.53→47.47 points but repair rate drops 89.5→75.3%. Among improved ten-fault submissions only 42.3% pass all pipeline checks. [PDF pp. 5–6](https://arxiv.org/pdf/2612.50976v1#page=6).
- 52.6% of unrepaired final faults had a prior repair (38.3% if only trials with measured test scores count). All ten observed repair-losing switches selected models better on both dev and held-out. For one newly introduced GRPO alignment error, isolated correction increases held-out score mean +16.82 across three seeds; only three of nine such selected corrections improve all three seeds. [PDF pp. 7, 20](https://arxiv.org/pdf/2612.50976v1#page=7).

## 5. Limitations and Future Work

Injected computational requirements and finite behavioral probes are not complete correctness. One session per system-workspace per setting in diagnostic track; iterative selection restricted to intact/ten-fault pipelines; correction impact varies by seeds/configuration. Agents themselves do not adapt weights; starting model reset each trial, so no demonstration of improving the improver. [PDF pp. 16–20](https://arxiv.org/pdf/2612.50976v1#page=20).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Strengthens the distinction between performance gate and semantic correctness gate; preserve verified repairs independently of selected checkpoint. Compare EviMap, EnvHarness and Recursive Self-Deterioration. [Pinned paper](https://arxiv.org/pdf/2612.50976v1).

## 7. Glossary

- Pipeline pass: every hidden computational requirement passes.
- Lost repair: initially faulty check passed earlier but failed at final submission.
