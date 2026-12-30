---
title: "Memory Self-Play: Self-Evolving Memory Agents That Learn from Raw Conversations Alone"
authors: "Ahmed Bahloul; Sikuan Yan; Yilun Liu; Zhengxi Lu; Yuqicheng Zhu; Boliang Liu; Yujun Wang; Zefeng Wang; Yanchen Liu; Volker Tresp; Yunpu Ma"
year: 2026
doi: "arXiv:2612.43997"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2612.43997v1"
pdf_pages: 17
pdf_sha256: "9765b435b584ddd80373ba0a31b861780a7bb28a75cce00805e2eaa5cece4ff6"
---

## One-line Summary

A shared RL policy co-trains memory writing, grounded question proposing and solving on raw dialogues, with marked backbone and memory-interface dependence.

## 1. Document Information

Exact [17-page pinned PDF](../papers/bahloul-2026-memory-self-play-self-evolving-memory.pdf), 2612.43997v1; retrieved 2026-12-30, SHA-256 recorded in manifest. Layout extraction and cited result pages checked. No independent experiment reproduction. No official code link verified from pinned PDF.

## 2. Key Contributions

- Generates training questions from conversations rather than relying on annotated QA targets for RL; shared policy trains writer, proposer and solver using downstream performance and between-memory differences. [PDF pp. 3–6](https://arxiv.org/pdf/2612.43997v1#page=3)

## 3. Methodology and Architecture

Writer emits attributed add/update/delete operations subject to a token budget; credit tracks gains in answerability of affected questions and penalizes extra tokens. Proposer has raw evidence access, generates grounded questions tested by gates and is rewarded for variation in answerability across alternative memories after correcting for solver noise. Solver sees only curated memory, not conversation; shared policy is updated role by role using group-relative advantages and judged correctness. Default training uses raw 27 LoCoMo conversations (2 released and 25 not in public benchmark), two held-out released conversations and annotated questions for checkpoint selection, 973 human-annotated questions from six other conversations for test. Thus training is annotation-free, not the entire evaluation/selection lifecycle. [PDF pp. 4–6](https://arxiv.org/pdf/2612.43997v1#page=4)

## 4. Key Results and Benchmarks

- LoCoMo token F1: Qwen3-4B 29.98 to 53.15, 8B 42.11 to 54.75; Gemma3-4B-it 5.11 to 30.37 partly repairs invalid writing format. Llama3.2-3B 7.99 to 11.49 at best checkpoint, later writer collapses. With fixed memory frameworks, Qwen3-8B Mem0 36.21 to 36.64 and A-MEM 37.53 to 40.63. [Table 1, PDF pp. 6–7](https://arxiv.org/pdf/2612.43997v1#page=6)
- Compared to literature baseline Memory-R2, higher F1 but lower judge accuracy (8B MemSP 78.11 vs 80.99). Baseline results taken from another paper. [Table 2, PDF p. 7](https://arxiv.org/pdf/2612.43997v1#page=7)

## 5. Limitations and Future Work

Small dialogue corpus with annotated validation; raw-data method does not establish private-data permission, long-term online personalization, or monotonic self-improvement. Self-judging can drift; much smaller cross-framework effects demonstrate interface dependence. Different model families require optimization changes. [PDF pp. 6–9](https://arxiv.org/pdf/2612.43997v1#page=6)

## 6. Related Work

[[concepts/procedural-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/zhang-2026-memdist-memory-guided-self-distillation]], [[self-improving-agents/fu-2026-self-play-meets-skill-evolution]].

Complements MemDist: memory is an object of learned capability rather than only a source of distilled trajectories. The shared writer/proposer/solver training and small framework-transfer effects motivate measuring compatibility. [PDF pp. 4–7](https://arxiv.org/pdf/2612.43997v1#page=4)

## 7. Glossary

- Attributed memory: each entry retains provenance of dialogue turns.
- Between-branch difficulty: question distinguishes quality of alternative memories above solver noise.
