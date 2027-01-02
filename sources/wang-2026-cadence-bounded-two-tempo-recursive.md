---
title: "Cadence: bounded two-tempo recursive self-improvement in language-model agents"
authors: "Feifan Wang"
year: 2026
doi: "arXiv:2612.46053"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-02"
arxiv_version: "2612.46053v1"
pdf_pages: 29
pdf_sha256: "18d0042e4b8ac9d9bbf2ef101b429b6b3ecdf6a2951bb88ee1190e6709906940"
---

## One-line Summary

Cadence separates within-game verified skill admission from between-game playbook revision and fixed promotion tests, yielding a selected strategy improvement in one Minecraft campaign.

## 1. Document Information

Exact [29-page pinned PDF](../papers/wang-2026-cadence-bounded-two-tempo-recursive.pdf), 2612.46053v1, retrieved 2027-01-02; SHA-256 in manifest. All pages have text; key result pages checked visually. No benchmark reproduced. Paper-linked [Cadence](https://github.com/woodywff/cadence) reachable HTTP 200; code and traces not reproduced.

## 2. Key Contributions

Separate the episode-local skill library, persistent playbook and fixed exam. A verified action remains local to a game; a trace-reading coach can edit strategy notes, goal, decision menu and planner configuration between games. [PDF pp. 1–4, 20](https://arxiv.org/pdf/2612.46053v1#page=20).

## 3. Methodology and Architecture

Promote only if candidate strictly outscores unchanged incumbent on the same promotion world. Frozen model, coach procedure, exam, seeds and gate. Four evaluation worlds, two planned games per world and arm; one retry for failed launch; planned unanalysable games score zero. No independent replicate of the outer evolution. [PDF pp. 12–14](https://arxiv.org/pdf/2612.46053v1#page=13).

## 4. Key Results and Benchmarks

- Evolved vs frozen initial playbook vs Voyager-style: 4.88, 4.00, 3.50 mean of six milestones; 5/8, 2/8, 1/8 full clears respectively. Seven analysable of eight planned in each arm. [Table 1, PDF p. 15](https://arxiv.org/pdf/2612.46053v1#page=15).
- Evaluation tokens among seven analysable games 6.16M, 7.29M, 6.63M respectively; excludes failed runs, embeddings and evolution/promotion. Changed-backbone transfer selected 2/3 clears vs 0/3 under planned denominator (one selected game double-failed); no initial-playbook arm, so not isolated transfer of evolution gain. [PDF pp. 17, 19–20](https://arxiv.org/pdf/2612.46053v1#page=19).

## 5. Limitations and Future Work

One selected artifact, one game benchmark, descriptive small sample; repeated games are not independent evolution replicates. Engineering failure zeros affect world-level means; ablations use three planned games and differ in world coverage. Transfer lacks initial-playbook control; coach not improved, no sustained acceleration or total-compute benefit. [PDF pp. 13, 15, 19–20](https://arxiv.org/pdf/2612.46053v1#page=20).

## 6. Related Work

[[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]], [[concepts/evaluating-self-improvement]].

The separation of verified local skill, persistent playbook and held-fixed acceptor complements harness work; it supports inspectable bounded artifact evolution, not evolution of the improver.

## 7. Glossary

- Fast tempo: game-local verified action library.
- Slow tempo: cross-game playbook revision.
