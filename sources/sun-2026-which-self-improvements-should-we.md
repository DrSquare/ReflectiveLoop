---
title: "Which Self-Improvements Should We Trust? Reliable Self-Improvement When Agents Reuse Their Benchmarks"
authors: "Xiaojing Sun; Yuhan Zeng; Zihua She; Xiao Wang"
year: 2026
doi: "arXiv:2609.33180"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-31"
arxiv_version: "2609.33180v2"
pdf_pages: 41
pdf_sha256: "20639707e89ee9b13f5bfde4ad30902b3d6a4390ad1c50b737cc2012472ce164"
---

## One-line Summary

REUSE restricts proposer feedback to promotion decisions and controls error over possible adaptive selection histories, rather than treating successive tests as independent.

## 1. Document Information

Exact [41-page pinned PDF](../papers/sun-2026-which-self-improvements-should-we.pdf), 2609.33180v2, retrieved 2026-12-31; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. No dedicated public implementation verified.

## 2. Key Contributions

Risk-controlled Evaluation Under Sequential Evolution allocates global error over round, number of former promotions and candidate index across possible histories, with a cumulative improvement certificate. Theory requires an independent evaluation sample and decision-only feedback. [PDF pp. 3–6](https://arxiv.org/pdf/2609.33180v2#page=3).

## 3. Methodology and Architecture

At each round propose up to K candidates through development data and prior accept/index decisions only. Test paired changes using history-specific error allocation, promoting a passing candidate; bounded-score extensions are discussed. Empirical Covertype binary classification: train 50k, dev 20k, repeated S sampled from 60k, untouched H 50k; Qwen2.5-7B-Instruct modifies scikit-learn pipelines for 200 rounds, K=8; 30 matched seeds per n=2k/10k. [PDF pp. 4–7, 33–35](https://arxiv.org/pdf/2609.33180v2#page=6).

## 4. Key Results and Benchmarks

- At n=2,000, REUSE yields +7.02 ± 0.26 pp on H and zero observed false promotions, vs empirical best-of-K +7.04 ± 0.08 pp and 75 false promotions; Bonferroni-style zero false and +2.35 pp. At n=10,000 REUSE +7.19 ± 0.13 pp and zero false, empirical best-of-K +7.19 ± 0.06 and 71 false; PACE-style +7.23 ± 0.02 and 3 false. Counts summed over 30 runs, uncertainty SE; H approximates population. [Table 1, PDF p. 7](https://arxiv.org/pdf/2609.33180v2#page=7).

## 5. Limitations and Future Work

Theory conditional on independent i.i.d. evaluation and restricted feedback; exposing detailed scores, traces, labels or leaked benchmark content violates conditions. Detection threshold grows with adaptive history; smaller gains become harder to verify. One binary classification setup with constrained candidate family; no universal guarantee for shifted domains or arbitrary live agents. [PDF pp. 4–8](https://arxiv.org/pdf/2609.33180v2#page=4).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Strengthens distinction between protected validation and repeatedly exposed benchmark. Complements Ruler-SI: noise/budget efficiency is not a simultaneous adaptive-reuse guarantee. Separate proposer observations from promotion-test evidence. [Pinned paper](https://arxiv.org/pdf/2609.33180v2).

## 7. Glossary

- False promotion: retained modification with non-positive population gain (or below configured margin).
- Decision-only feedback: only promotion decisions and accepted index from S reach proposer.
