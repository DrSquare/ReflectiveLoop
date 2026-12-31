---
title: "Self-evolving AI agents acquire and transfer experimental know-how"
authors: "Kailu Zhou; Abdur-Raheem Al-Hallak; Logan Sundaram; Ruhi Yusuf; Jianyao Gu; James Hu; Shawn Chen; Yulong Dong; Zheshen Zhang"
year: 2026
doi: "arXiv:2612.48797"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-31"
arxiv_version: "2612.48797v1"
pdf_pages: 23
pdf_sha256: "7257b61835d299b031e7102b84b2287451a2a4faff83c32986b8e8c1df4a6e6c"
---

## One-line Summary

eSPIRIT accumulates explicit experimental workflows, tool coordination, empirical lessons and data, and transfers them to related tasks and instruments.

## 1. Document Information

Exact [23-page pinned PDF](../papers/zhou-2026-self-evolving-ai-agents-acquire.pdf), 2612.48797v1, retrieved 2026-12-31; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. No dedicated public code link verified.

## 2. Key Contributions

Supervisor, theorist and experimentalist alternate simulation and physical measurements through user-defined safety gates; shared external memory consolidates procedures and observations across sessions. The task-specific instrument interface remains fixed and human-defined. [PDF pp. 2–4](https://arxiv.org/pdf/2612.48797v1#page=3).

## 3. Methodology and Architecture

Evaluate memory versus no memory (and workflow-only or data-only alternatives) on quantum optical receiver optimization and a nonlinear photonics chip. Receiver 6QAM memory transfers to 8QAM without 8QAM-specific training data in that memory; chip memory evolves through new-device preliminary runs. Same initial receiver tree and tool interface; measure simulation time separately from physical hardware error. [PDF pp. 4–12](https://arxiv.org/pdf/2612.48797v1#page=9).

## 4. Key Results and Benchmarks

- 6QAM: reported measured error 2.46% at 1,093 nodes versus 2.49% at 3,280 for prior QREAL at mean photon number 6.6. With memory, three runs reach simulated error <2% in 25–55 min; no-memory three runs none by 90 min; workflow alone nearly matches complete memory. [PDF pp. 5–6, 10](https://arxiv.org/pdf/2612.48797v1#page=10)
- 8QAM: memory reaches simulated <9.35% in 25–37 min (3/3), no-memory 99/112 min and third not by 150 min. Best final simulated results catch up; measured optimized receiver error 8.6% vs conventional 12.2%, 29% relative reduction. On second chip, five preliminary memory-assisted runs inform two evolved-memory successes at 19 and 33 min; no-memory 0/2 by 60 min. [PDF pp. 10–12](https://arxiv.org/pdf/2612.48797v1#page=12).

## 5. Limitations and Future Work

Small run counts and two related physical platforms; chip result uses adaptation on the recipient device, not zero-shot transfer. Human demonstration for photonics, researcher-designed safety gates, platform simulation and tool calibration matter. No evidence the general LLM itself becomes a better optimizer; report memory acquisition and reuse costs separately. [PDF pp. 10–13](https://arxiv.org/pdf/2612.48797v1#page=12).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Strengthens evidence for reusable procedural memory in authentic experiments while narrowing universality: transferred know-how works with domain-specific models, measured feedback and instrument constraints. Compare ModularRSI and Memory Self-Play. [Pinned paper](https://arxiv.org/pdf/2612.48797v1).

## 7. Glossary

- QAM: quadrature amplitude modulation.
- Explicit know-how: persistent workflow, tools, lessons and data.
