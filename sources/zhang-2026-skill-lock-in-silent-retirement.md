---
title: "Skill Lock-In: Silent Retirement Failures in Self-Evolving LLM Skill Libraries"
authors: "Xing Zhang; Guanghui Wang; Yanwei Cui; Ziyuan Li; Wei Qiu; Fangwei Han; Bing Zhu; Peiyang He"
year: 2026
doi: "arXiv:2612.38463"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-02"
arxiv_version: "2612.38463v1"
pdf_pages: 21
pdf_sha256: "0c5ad5663060d86ef753a5b926c714c58ddeaceb99dd51dabb7f9e32f731900c"
---

## One-line Summary

PAWL uses randomized skill withholding and sequential confidence bounds to retire harmful advice and govern admission under biased feedback, but broad held-out accuracy gains remain unestablished.

## 1. Document Information

Exact [21-page pinned PDF](../papers/zhang-2026-skill-lock-in-silent-retirement.pdf), 2612.38463v1, retrieved 2027-01-02; SHA-256 in manifest. All pages have text; key result pages checked visually. No benchmark reproduced. No paper-linked implementation verified.

## 2. Key Contributions

Marginal skill contribution needs evidence on routed tasks rather than raw success counts. Under constant informative arm-blind feedback and matched population references, zero retains its sign; a permissive negative admission bar can permit larger true harm as feedback attenuates. [PDF pp. 2–4](https://arxiv.org/pdf/2612.38463v1#page=4).

## 3. Methodology and Architecture

Randomized no-skill audits update task-matched references; predictable skill-arm residuals feed anytime-valid empirical-Bernstein bounds across skills/times. Retire with upper bound below zero, admit with lower bound above bar (default −0.15; stricter +0.02), expire without claiming harm. Experiments share solver/router/synthesis across lifecycle arms. [PDF pp. 4–5](https://arxiv.org/pdf/2612.38463v1#page=4).

## 4. Key Results and Benchmarks

- MBPP+ simulated false-pass 0.45: 16/18 harmful retirements vs 2/18 success-count at shared horizon; IFBench false-pass 0.70 both 0/9, illustrating exposure failure. [Fig. 2, Table 2, PDF pp. 6–7](https://arxiv.org/pdf/2612.38463v1#page=6).
- Expanded MBPP+ probation under bias admitted 15/18 helpful and 0/18 harmful plants, versus point-estimate residual gate 18/18 helpful and 13/18 harmful. Expanded cohort changes horizon, insertion timing and capacity together. For a positive +0.02 threshold, recorded replay certification falls from 714/1448 point-estimate crossings to 64/1448 bounds, median observations 20 vs 94. [PDF pp. 8–9](https://arxiv.org/pdf/2612.38463v1#page=8).

## 5. Limitations and Future Work

Confidence sequence covers residual mean, not uncertainty of estimated no-skill references; causal sign guarantee needs matched references and arm-blind informative feedback. Live judges distort arms unequally. Exposure and evidence cost can prevent useful admission, and held-out intervals establish neither broad accuracy gain nor equivalence. [PDF pp. 5, 8–9](https://arxiv.org/pdf/2612.38463v1#page=9).

## 6. Related Work

[[concepts/procedural-self-improvement]], [[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/sun-2026-which-self-improvements-should-we]].

Strengthens the argument for domain- and routed-task-specific causal evaluation of a skill; retirement and admission have asymmetric objectives, and repeated inspections require appropriate error control. Certification is not a demonstrated second-order improvement.

## 7. Glossary

- PAWL: Paired Anytime-valid Watchdog for Libraries.
- Audit: randomized withholding of a skill on an applicable task.
