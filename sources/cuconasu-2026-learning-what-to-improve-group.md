---
title: "Learning What to Improve: Group-Level Gap Detection for Self-Evolving Agents"
authors: "Florin Cuconasu; Kwei-Herng Lai; Mohammad Alqudah"
year: 2026
doi: "arXiv:2612.50973"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-01"
arxiv_version: "2612.50973v1"
pdf_pages: 17
pdf_sha256: "5d135823a7b85ed029b86a8c4c079222595d6d92556d7f61a003f277c5e20ea0"
---

## One-line Summary

Learns an interpretable group-specific gap definition from conversations and feedback, improving detection recall before any downstream agent changes are attempted.

## 1. Document Information

Exact [17-page pinned PDF](../papers/cuconasu-2026-learning-what-to-improve-group.pdf), 2612.50973v1, retrieved 2027-01-01; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. No paper-linked public code or production data verified.

## 2. Key Contributions

Instead of assuming the target of optimization is given, infer actionable shared workflow shortfalls from patterns spanning participants and time. A detector expands an external gap memory with evidence and status, while a separate definer edits the decision criterion. [PDF pp. 1–3](https://arxiv.org/pdf/2612.50973v1#page=2).

## 3. Methodology and Architecture

Insight extractor reads a conversation, current definition and available feedback; refiner aggregates insights and past accepted/rejected revisions to edit properties, values and decision rule. Synthetic data use fixed 33/20/50 conversations (66/38/83 gaps) for train/validation/test, nine candidates per run with nonregression gate; production uses 153 training threads, 30 temporally later test threads, 17 expert-labeled gaps and no validation gate. Four detector models, three independent pipeline repeats; no model training. [PDF pp. 3–4, 7](https://arxiv.org/pdf/2612.50973v1#page=4).

## 4. Key Results and Benchmarks

- Synthetic mean recall 55.3→63.5% (GEPA 58.7%); mean precision 78.4→79.1%, F1 63.0→69.1. DS-Pro stays at 78.3 because all candidate edits are rejected.
- Production mean recall 46.1→63.7% (+17.6 points, +38.2% relative), precision 93.2→84.2%, F1 59.7→70.4. No GEPA production arm because training examples lack its required labeled feedback. F1 is computed from mean precision/recall per model. [Tables 1–3, PDF pp. 4, 7](https://arxiv.org/pdf/2612.50973v1#page=4).

## 5. Limitations and Future Work

One internal group corpus, only 17 labeled test gaps, repeated runs reuse the fixed test; benchmark is gap detection, not proof that fixes improve workflow or downstream rewards. Production learning accepts edits without independent validation, precision declines and drift/gaming remains a risk; live triggers are proposed future work. [PDF pp. 4–5, 7](https://arxiv.org/pdf/2612.50973v1#page=5).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Strengthens group/domain-specific target discovery; a transferable optimizer still needs local evidence and an independently protected release gate. Compare continual personal agents and REUSE: the learned diagnostic criterion is not itself an independent certification of improvement. [Pinned paper](https://arxiv.org/pdf/2612.50973v1).

## 7. Glossary

- Gap: observable agent-addressable workflow shortfall.
- Definer: insight extractor plus refiner; modifies a readable criterion.
