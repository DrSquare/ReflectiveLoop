---
title: "Physical RSI Gym: An Evaluation Framework for Physical Recursive-Self-Improvement"
authors: "Fan Yang; Junsong Wu; Yihui Cai; Chenyang Fu; Ruiyuan Zhang; Xianyang Liu; Ge Yan; Qian Feng; Xinyang Han; Jiankai Sun; Guanchu Wang; Boyi Li; Tianyu Shi; Zhenya Lin; Guang Chen; Weinan Zhang; Xia Hu; Jun Wang; Shangding Gu"
year: 2026
doi: "arXiv:2612.50975"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-01"
arxiv_version: "2612.50975v1"
pdf_pages: 22
pdf_sha256: "fc5217cbcf3e5cd937e19258106a47ff7014b28986e0939e71a4600500e58bcf"
---

## One-line Summary

Unifies seven physical-agent methods and separates transfer of initial capability from transfer of subsequent adaptation, with frequent regression and forgetting.

## 1. Document Information

Exact [22-page pinned PDF](../papers/yang-2026-physical-rsi-gym-an-evaluation.pdf), 2612.50975v1, retrieved 2027-01-01; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. Paper-linked [RSI Gym](https://github.com/SAIL-Research-Lab/RSI-Gym) returned HTTP 200; contents not audited.

## 2. Key Contributions

Standardizes environment, storage, execution services without replacing each native improvement procedure. Measures normalized best gain, sustainability, budget-weighted instability, forward/backward transfer, and final adaptive gain decomposed into initial advantage and differential subsequent gain. [PDF pp. 4–10](https://arxiv.org/pdf/2612.50975v1#page=10).

## 3. Methodology and Architecture

Seven integrated methods and three supported benchmarks; experiments on eight LIBERO-PRO and six RoboDojo tasks in seven pairs. Compare native model with shared DeepSeek backbone, valid held-out episodes and equally weighted tasks/directions. Both task orders and source retest; track interaction steps, development and recurring token cost rather than impose equal token budget across differing execution modes. [PDF pp. 9–11, 20–21](https://arxiv.org/pdf/2612.50975v1#page=11).

## 4. Key Results and Benchmarks

- 54/81 multi-update trajectories (66.7%) regress at least once. In 95 directions with source improvement, 32.6% show forgetting versus 12.6% negative forward transfer; 67.7% of forgetting cases lose at least half of source gain.
- 44/53 positive forward-transfer directions gain fewer raw points during adaptation; ceiling correction changes interpretation: in 42 eligible nonperfect initial directions, 21 still have smaller normalized gain. Across 138 directions, only eight (5.8%) have both positive initial and improvement transfer. [PDF pp. 11–14, 21–22](https://arxiv.org/pdf/2612.50975v1#page=12).
- Matched cost comparison changes Pareto balance: reasoning-agent share 71.4% when cost is physical steps, 25% for total tokens after 10 deployment episodes, zero after 100. These deployment total costs are estimates. [PDF pp. 12–13, 21](https://arxiv.org/pdf/2612.50975v1#page=13).

## 5. Limitations and Future Work

Reported benchmarks are simulated manipulation tasks, not evidence of physical hardware deployment; only task pairs, not extended sequences. Unequal resource use and native LLM settings can confound methods; ceiling effects and finite episode measurement affect estimated transfer. [PDF pp. 11, 14, 21–22](https://arxiv.org/pdf/2612.50975v1#page=22).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Directly narrows universal RSI claims: transfer of task competence differs from ability to learn the target, and prior gain need not survive. Compare EmbRSI-Bench, ParetoRSI-Gym and eSPIRIT. [Pinned paper](https://arxiv.org/pdf/2612.50975v1).

## 7. Glossary

- FWT: target zero-shot change after source adaptation.
- BWT: change in source success following target adaptation.
- Improvement transfer: final adaptive advantage minus FWT.
