---
title: "EviMap: Measured Evidence as Memory for Self-Improving LLM Agent Harnesses"
authors: "Yan Zhan; Ziteng Feng; Yuxiang Xie; Zhenyu Cui; Mengkai Hou; Wanting Zhang; Tingyuan Zhu; Xin Wang; Yunze Song; Shaobo Liu; Zhijun Gao"
year: 2026
doi: "arXiv:2612.48915"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-31"
arxiv_version: "2612.48915v1"
pdf_pages: 23
pdf_sha256: "bc608ae16b7c35995dac2721f313c0c0a315fbe440aa99b680df6b959a725388"
---

## One-line Summary

A shared evidence map of version-by-task outcomes and paired traces distinguishes overall harness gains from individual claimed fixes.

## 1. Document Information

Exact [23-page pinned PDF](../papers/zhan-2026-evimap-measured-evidence-as-memory.pdf), 2612.48915v1, retrieved 2026-12-31; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. Paper-linked [code](https://github.com/EviMap/EviMap) and [dataset](https://huggingface.co/datasets/YanZhanPKU/EviMap-Harnesses) returned HTTP 200; contents not audited.

## 2. Key Contributions

Use prior pass rates and stability to steer proposals and candidate screening, verify aggregate gain and individual fixes separately, store measured outcomes rather than proposer diary alone. A fresh leader rerun reduces selection bias under stated screening assumptions. [PDF pp. 2–6](https://arxiv.org/pdf/2612.48915v1#page=3).

## 3. Methodology and Architecture

Fixed 27B executor in VERSE with a separate proposer; three edits per round for 12 rounds for Meta-Harness, Edit ledger and EviMap. Same starting harness; OfficeQA and BrowseComp-Plus question answering plus AppWorld challenge (optimize challenge, evaluate challenge and normal). Confirmation on selection tasks where parent/child disagree; paired reruns and growth cap. Three searches per method and three test runs per search. [PDF pp. 3–7](https://arxiv.org/pdf/2612.48915v1#page=7).

## 4. Key Results and Benchmarks

- Table 1 mean test accuracy Meta-Harness→EviMap OfficeQA 58.5→64.8 (+6.3 pp), BrowseComp-Plus 33.1→41.7 (+8.6 pp); AppWorld Challenge 87.5→88.7, Normal 93.6→93.9. Held evaluation rules fixed on OfficeQA, diary 62.6→map plus guidance 64.8. [PDF pp. 7–9](https://arxiv.org/pdf/2612.48915v1#page=7)
- Independent six-run retests per version/question: 23 apparent fixes with all historical failures had parent pass rate 31.9%, edited 50.0%, only 12/23 strict wins; mixed-history 40 cases 51.7→64.2, 18/40 strict wins. Cases may share edits; avoid causal attribution of every fix. [Table 4, PDF pp. 10–11](https://arxiv.org/pdf/2612.48915v1#page=10).

## 5. Limitations and Future Work

Three searches each, not broad optimizer transfer; map bundles proposer guidance and screening changes and differs in episode cost. OfficeQA EviMap mean 2,935 episodes vs Meta-Harness 2,662, BrowseComp-Plus 3,123 vs 3,497. Selected retrospective fix pairs not independent edits; repeated validation does not yield unrestricted reuse guarantee. [PDF pp. 9–11](https://arxiv.org/pdf/2612.48915v1#page=11).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Strengthens need to store actual paired evidence rather than narrative credit; rerun the unchanged parent, not just the child, to detect lucky success. Compare Ruler-SI and REUSE for gate efficiency versus statistical guarantees. [Pinned paper](https://arxiv.org/pdf/2612.48915v1).

## 7. Glossary

- Apparent fix: child succeeds on task previously failed by the parent.
- Evidence map: measured version/task histories and traces.
