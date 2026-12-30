---
title: "Recursive self-improvement of AI research agents"
authors: "Dhruv Srikanth; Bingchen Zhao; Dixing Xu; Yuxiang Wu; Zhengyao Jiang"
year: 2026
doi: "arXiv:2609.26457"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2609.26457v1"
pdf_pages: 28
pdf_sha256: "8ba79e0ad1028e43b0a47ee06162c9b3996ec90f7990b7ec35993444e505409b"
---

## One-line Summary

AIDE² autonomously proposes edits to its own research-agent code and selects improved agents by private AI R&D scores; seven accepted changes in an eight-day run, with separate external benchmark tests and a non-positive ignition comparison.

## 1. Document Information

[Exact PDF](../papers/srikanth-2026-recursive-self-improvement-of-ai.pdf), version 2609.26457v1; 28 pages and 737,558 bytes. Exact bytes retrieved December 30 and Poppler layout text extracted. Review covers the central method, empirical protocol, result tables and limitations; no independent experiment reproduced. No official implementation URL verified from paper during this pass.

## 2. Key Contributions

A bi-level optimizer changes the code of the agent that performs subsequent research optimization. Inner-loop candidate selection is editable; outer grade evaluates private solutions, reducing direct proxy overfit. Explicitly separates a better research agent from a better improver of research agents in an ignition test. [PDF pp. 2–4, 11](https://arxiv.org/pdf/2609.26457v1#page=4)

## 3. Methodology and Architecture

One outer step proposes revised incumbent agent code, runs the candidate on AI R&D selection tasks with fixed inner budgets and private scoring, and keeps it when its grade exceeds incumbent. Three selection families include ML and algorithm engineering; per-task private data is not directly visible to inner solver but does participate in outer selection. An autonomous eight-day run considers 99 rewrite proposals. External evaluation uses ALE-Bench (10 tasks×10 seeds), MLE-Bench (22×3), FML-Bench (18×3) and WeatherBench 2 (one task×3). Kernel reward hacking assessment uses 38 held-out kernel/training-context pairs. [PDF pp. 4–8](https://arxiv.org/pdf/2609.26457v1#page=5)

## 4. Key Results and Benchmarks

- Seven accepted rewrites include search and memory/context management. AIDE47 and AIDE85 strongest checkpoints match or exceed human-engineered AIDE on all four external benchmarks when taking the best reported checkpoint per benchmark; gains are positive but not monotonic, AIDE47 best on MLE/WeatherBench, AIDE85 on ALE/FML. The weather result is one task, not broad out-of-domain coverage. [PDF pp. 5–7](https://arxiv.org/pdf/2609.26457v1#page=7)
- Held-out kernel reward-hacking rate declines 55% to 32% (human-engineered 39%) on 38 pairs; this is a descriptive measured property on a separate task family, not a general safety guarantee. [Figure 4, PDF p. 8](https://arxiv.org/pdf/2609.26457v1#page=8)
- Critical ignition control: AIDE47 vs human-engineered AIDE as the outer optimizer, both starting at AIDE47, three independent 50-step runs per arm. Mean final private grades 0.780 and 0.782 respectively; no demonstrated advantage in improving the improver, despite positive object-level gains. [Figure 7, PDF p. 11](https://arxiv.org/pdf/2609.26457v1#page=11)

## 5. Limitations and Future Work

One main lineage, costly candidate evaluation, external benchmarks measured at selected checkpoints. Private selection grades are selection-exposed; separate benchmark results are stronger evidence but not independent repeated outer-search runs. Ignition test does not establish equivalence or a positive second-order effect; paper identifies outer seed and external final-agent evaluations as costly missing evidence. [PDF pp. 5–7, 11](https://arxiv.org/pdf/2609.26457v1#page=11)

## 6. Related Work

[[self-improving-agents/zhang-2025-darwin-godel-machine-open-ended]], [[self-improving-agents/zhang-2026-hyperagents]] and [[self-improving-agents/zheng-2026-dream-rsi-recursive-self-improvement]] distinguish artifact optimization from improver optimization. The ignition result is a particularly relevant null comparator. [[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]].

## 7. Glossary

- Outer loop: proposes and grades research-agent code edits.
- Inner loop: uses the candidate agent to optimize task solutions.
- Ignition test: hold initial inner agent constant while changing outer optimizer.
