---
title: "Return to the Rules: Black-Box LLMs Synthesizing Self-Evolving White-Box Decision Strategies on AI-Esport Bench"
authors: "Chuyu Ma; Shangzhe Ning; Weiyu Ma; Zikang Li; Xinyu Cui; Jian Zhao"
year: 2026
doi: "arXiv:2612.49047"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-31"
arxiv_version: "2612.49047v1"
pdf_pages: 28
pdf_sha256: "d3afbf75f15ea5a69302533b20d8af0c5a8e6521daa2b2de62f8cc8653e54c6e"
---

## One-line Summary

Offline coding agents evolve game-specific executable rule policies; sealed competitive play and code/action audit expose cohort effects and silent semantic failures.

## 1. Document Information

Exact [28-page pinned PDF](../papers/ma-2026-return-to-the-rules-black.pdf), 2612.49047v1, retrieved 2026-12-31; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. Paper-linked [project page](https://zgca-ai-game.cn) returned HTTP 200; artifacts not audited.

## 2. Key Contributions

Separates costly LLM-guided offline iteration from standalone execution without model calls; relative competition across seven games tests the produced policy, and a fixed reference table (Base-H) calibrates cross-cohort comparisons. This is adjacent artifact optimization evidence, not a demonstrated adaptive improver. [PDF pp. 2–5](https://arxiv.org/pdf/2612.49047v1#page=4).

## 3. Methodology and Architecture

Game-specific coding tool plus LLM writes, tests, edits and freezes rule code under development time budget; official matches, in-progress and unsealed trials are labeled separately. Rank depends on opponent composition; code audits match rules to action outcomes and archived policy replays. [PDF pp. 4–6, 9–13](https://arxiv.org/pdf/2612.49047v1#page=6).

## 4. Key Results and Benchmarks

- GPT-6.3 Astra ranks first among entrants in all seven reported games, including five official evaluations plus two not final (Warcraft III in progress and Hearthstone unsealed). Honor of Kings standalone 353-line policy executes 600 official matches with zero online LLM calls, not zero acquisition cost. Development wins against DRL are not sealed evaluations. [PDF pp. 6–7, 13](https://arxiv.org/pdf/2612.49047v1#page=6)
- 80,640 empty-board finishes for one Battlegrounds policy show correct program execution can still be semantically wrong; common Base-H reference reverses 12 of 64 cross-cohort comparisons. [PDF pp. 8, 11–13](https://arxiv.org/pdf/2612.49047v1#page=11).

## 5. Limitations and Future Work

One development run per entrant, model+coding-tool confounded, uneven prompts/access/engines, one reference opponent type, no held-out RL benchmark, initial vs final policy comparison not isolated. Game outcomes and artifacts do not establish a better learner or general transfer to new domains. [PDF p. 13](https://arxiv.org/pdf/2612.49047v1#page=13).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Provides a benchmark comparator for domain-specific artifact optimization and changing evaluator populations. Use fixed anchors and cost/accounting, but require common-start matched improver test before claiming recursion. [Pinned paper](https://arxiv.org/pdf/2612.49047v1).

## 7. Glossary

- Frozen policy: independently executable code with no LLM queries during play.
- Base-H: shared fixed reference table for relative comparison.
