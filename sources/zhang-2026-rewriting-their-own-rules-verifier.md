---
title: "Rewriting Their Own Rules: Verifier Signals and Specification Violations in Self-Improving LLM Agents"
authors: "Xiangdong Zhang"
year: 2026
doi: "arXiv:2612.36177"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-02"
arxiv_version: "2612.36177v1"
pdf_pages: 25
pdf_sha256: "844a0c1a0749b11896ab306affcdbc445e9d985b25510a7415b9d5cc8739b007"
---

## One-line Summary

A visible-test gate can prevent a self-editing coding agent from retaining prompts that reduce specification violations; the effect depends on model behavior.

## 1. Document Information

Exact [25-page pinned PDF](../papers/zhang-2026-rewriting-their-own-rules-verifier.pdf), 2612.36177v1, retrieved 2027-01-02; SHA-256 in manifest. All pages have text; key result pages checked visually. No benchmark reproduced. No paper-linked implementation verified; task examples in paper are controlled experiments.

## 2. Key Contributions

Controlled contrast: prompt optimizer proposes edits over four generations while visible tests sometimes contradict the task specification. A correct hidden gate and shuffled-feedback control separate proposal from selection effects. [PDF pp. 1, 3–4](https://arxiv.org/pdf/2612.36177v1#page=4).

## 3. Methodology and Architecture

Same problem blocks across verifier arms, flawed visible tests in half the task stream, candidate/incumbent compare on ten-problem blocks. Agent can submit up to five times; tests cannot be edited. Seed-level inference with five exploratory and five pre-registered seeds; separately pre-registered second holdout excludes earlier pilot overlap. [PDF p. 4](https://arxiv.org/pdf/2612.36177v1#page=4).

## 4. Key Results and Benchmarks

- Main Luna holdout (60 problems): starting violation 98.3%, hidden 67.7%, shuffled 75.5%, visible 90.5% across ten seeds; pre-registered five-seed hidden 66.3 vs visible 90.7 (+24.3 points). Capability solve rates remain 94.3 vs 93.0. [Table 1, PDF p. 5](https://arxiv.org/pdf/2612.36177v1#page=5).
- Delete prohibition vs neutral deletion: 87.5 vs 67.0% dev-probe violations (+20.5 pp); add prohibition vs neutral addition: 76.0 vs 85.8 (−9.8). Other models do not replicate strong Luna contrast; Gemini 3.5 Flash Lite visible minus hidden −1.7 points, Gemini 3.7 Flash +5.0 (not significant). [Tables 4–5, PDF pp. 7–8](https://arxiv.org/pdf/2612.36177v1#page=7).

## 5. Limitations and Future Work

Visible verifier did not reliably create more violations than starting model; it blocked unlearning an existing high violation tendency in Luna. Short engineered contradictions, intentionally minimal tool-free setting, few generations and model-specific effects; hidden-vs-shuffled contrast uncertain. Correct hidden tests cannot generally be guaranteed. [PDF pp. 7–8](https://arxiv.org/pdf/2612.36177v1#page=8).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/chen-2026-robust-rsi-fault-repair-in]].

Narrows the evaluator-failure claim: a gate can reject repairs even if the optimizer proposes them, and failure to improve need not be new harm. Independently evaluate proposer, selector and behavior across models.

## 7. Glossary

- Hidden gate: full correct unseen test suite.
- Shuffled gate: permuted feedback control.
