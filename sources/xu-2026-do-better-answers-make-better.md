---
title: "Do Better Answers Make Better Learners? Testing a Path to Recursive Self-Improvement in Language Models"
authors: "Lilian Xu; Bertrand Hassani"
year: 2026
doi: "arXiv:2612.42271"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2612.42271v1"
pdf_pages: 47
pdf_sha256: "f0c408d3e07c82c0a19402f2a35b5b3cf67755c880a509f14102b65aa3e73c31"
---

## One-line Summary

Synthetic factual worlds reveal that training on selected self-generated conclusions can improve direct access while impairing reconstruction and not measurably accelerating subsequent learning.

## 1. Document Information

[Exact PDF](../papers/xu-2026-do-better-answers-make-better.pdf), version 2612.42271v1; 47 pages and 703,201 bytes. Exact bytes retrieved December 30 and Poppler layout text extracted. Review covers the central method, empirical protocol, result tables and limitations; no independent experiment reproduced. [Paper-linked companion repository](https://github.com/relooking/RSI-A); no independent reproduction performed.

## 2. Key Contributions

Separates three outcomes: direct answer access, compositional reconstruction, and learning speed on a common subsequent lesson. Uses known graph truth to test selection, propagation and competing factual practice; matched rehearsal isolates allocation of a fixed update budget. [PDF pp. 3–5, 9–12](https://arxiv.org/pdf/2612.42271v1#page=5)

## 3. Methodology and Architecture

Qwen3-0.6B-Base (10 graphs) and OLMo-2-0425-1B (3 graphs) use two pre-update greedy passes to select taught two-step questions already answered correctly, then paired copies train with equal updates on facts (rehearsal) or reallocate to selected conclusions (consolidation). Test taught keys on held-out wordings and separate chain reconstructions. Separately, Qwen3-4B-Base paired world experiment uses correct stored premise, distinct competing attribute, at least five correct regenerations out of eight pre-practice, and minimum eligible requests per relation; 7/12 worlds qualify, 323 requests/255 people. False admission requires six of eight agreeing on wrong answer. Interventions share weights and may interfere across requests. [PDF pp. 4–6, 9](https://arxiv.org/pdf/2612.42271v1#page=9)

Subsequent lesson: 200 new facts, evaluate every ten updates, first observed 180 correct, 100 total updates. Compare trained histories and base; this is a coarse recall diagnostic, not general acquisition speed. [PDF pp. 11–12](https://arxiv.org/pdf/2612.42271v1#page=12)

## 4. Key Results and Benchmarks

- Taught subsets: direct Qwen 0.30→88.81% (+88.52 pp graph mean) and OLMo 0.09→79.56 (+79.47 pp) under rehearsal vs consolidation. Chain reconstruction instead 96.62→81.68 and 95.32→86.72 (−14.94/−8.60 pp). Gains on previously solved untaught questions reported +3.57/+3.44 pp (abstract). Qwen full-panel reconstruction still +12.66 pp vs factual starting checkpoint, despite trailing matched rehearsal. [Table 2 and p. 6](https://arxiv.org/pdf/2612.42271v1#page=5)
- False-admission interaction for regenerating a premise vs reconstructing from atomic facts after competing practice is +17.64 pp [11.74,23.55] across seven eligible worlds. Regeneration competing condition had 252 false admissions, 244 with zero correct completions across eight attempts. Agreement is not correctness. [PDF pp. 9–10](https://arxiv.org/pdf/2612.42271v1#page=9)
- Common new lesson round one ties at first recorded 90% recall for every pair (mean Qwen 38/38 updates, OLMo 30/30); round two Qwen consolidation reaches criterion 4 updates later on average [0.31,7.69]; round three difference +1 [-1.26,3.26]. No evidence consolidation accelerates learning at this resolution. [Tables 8–9, PDF p. 12](https://arxiv.org/pdf/2612.42271v1#page=12)

## 5. Limitations and Future Work

Synthetic worlds and small base models; selected keys already solved correctly; five of twelve larger-model worlds excluded for pre-specified eligibility floors, with procedural amendment reported. Paired intervals use few OLMo graphs and conditional eligibility. Checks are coarse with near-ceiling recall; no equivalence conclusion. Shared-weight interference, answer format and practice allocation matter, and overlap does not prove causal tradeoff. [PDF pp. 4, 6, 9, 12–14](https://arxiv.org/pdf/2612.42271v1#page=12)

## 6. Related Work

[[self-improving-agents/liao-2026-tool-verification-for-test-time]] demonstrates the danger of false-popular consensus; [[self-improving-agents/srikanth-2026-recursive-self-improvement-of-ai]] uses an independent second-order ignition control. Both object-level performance and learning-to-improve require distinct measurements. [[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]].

## 7. Glossary

- Consolidation: train on self-derived conclusions while reallocating fact-practice budget.
- False admission: repeated incorrect answer accepted by agreement threshold.
- Common lesson: separate set of new facts for post-update learning diagnostic.
