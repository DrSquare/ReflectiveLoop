---
title: "Peacodec: Automatic Compressor Discovery with AI"
authors: "Dongyin Hu; Mingmin Zhao"
year: 2026
doi: "arXiv:2612.51042"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-01"
arxiv_version: "2612.51042v1"
pdf_pages: 14
pdf_sha256: "b4b3dd212d627757b961a76cf5d563f380a1808c15083377232407810f9713af"
---

## One-line Summary

Multi-session compressor discovery carries code and independently measured facts between fresh agent sessions, reducing per-call context without a consistent total-token or quality gain.

## 1. Document Information

Exact [14-page pinned PDF](../papers/hu-2026-peacodec-automatic-compressor-discovery-with.pdf), 2612.51042v1, retrieved 2027-01-01; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. Paper-linked [project page](https://peacodec-site.pages.dev/) (access check recorded in log); implementation not audited.

## 2. Key Contributions

An adjacent artifact-optimization comparator: branch-based multi-session search retains hypotheses, dev scores, failed probes and commits; narrative reports are explicitly not authoritative measurements. The output standalone codec needs no online LLM. [PDF pp. 2–3](https://arxiv.org/pdf/2612.51042v1#page=3).

## 3. Methodology and Architecture

Four agent/model systems each run once per ten tasks (nine datasets/five rate–fidelity specs) at 3 hours active time, same CPU/memory caps. Dev-only read mounts, immutable scoring index, fresh test environment, selected best valid dev commit evaluated once on disjoint test. Compare one-session vs multi-session on three tasks/two models with same active time. [PDF pp. 3–5, 11](https://arxiv.org/pdf/2612.51042v1#page=4).

## 4. Key Results and Benchmarks

- Best among four MS-RSI agents beats strongest listed baseline on all ten test tasks; best sensing NMSE reductions 6.5–27.9 dB, scientific bitrate 13.5–75.8%. Individual model coverage differs. [Figure 3, pp. 4–5](https://arxiv.org/pdf/2612.51042v1#page=4).
- Six paired workflow comparisons: 2.3–4.2× reduction in mean input per call; geometric mean baseline-relative gain 1.73× single-session vs 1.66× multi-session. Codex makes 802 vs 205 calls on radar and 689 vs 242 on climate, increasing total inputs despite smaller calls. Estimated API costs across conditions range $4.87–27.71. [PDF pp. 5, 11](https://arxiv.org/pdf/2612.51042v1#page=11).

## 5. Limitations and Future Work

One run per agent-task, heterogeneous model+scaffold, best-of-four not typical single run; task-specific codecs, no cross-task improver learning or independent second-order comparison. Active time excludes usage pauses; model costs partly estimated, no clinical validation of image fidelity. [PDF pp. 4–6, 11](https://arxiv.org/pdf/2612.51042v1#page=5).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Supports versioned external memory and trusted dev-score records; narrows claim that context resets lower total costs or improve the improver. Compare EviMap and RSI-Kernel. [Pinned paper](https://arxiv.org/pdf/2612.51042v1).

## 7. Glossary

- MS-RSI: fresh-session branch-based artifact optimization.
- NMSE: normalized mean square error.
