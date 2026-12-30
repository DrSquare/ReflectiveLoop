---
title: "Ruler-SI: Noise-Calibrated Adaptive Validation for Agent Self-Improvement"
authors: "Ziming Li; Jiatan Huang; Xiaoguang Guo; Xiao-ming Wu; Zehong Wang; Yanfang Ye; Chuxu Zhang"
year: 2026
doi: "arXiv:2612.43788"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2612.43788v1"
pdf_pages: 25
pdf_sha256: "ff476954bbdf9fb52e6f9050ea1731b0c9e3793600b2f61189a15e8cdf154dfd"
---

## One-line Summary

Adaptive paired evaluation reallocates validation effort from clear to uncertain candidates and selects revisions with uncertainty-aware lower bounds.

## 1. Document Information

Exact [25-page pinned PDF](../papers/li-2026-ruler-si-noise-calibrated-adaptive-validation.pdf), 2612.43788v1; retrieved 2026-12-30, SHA-256 recorded in manifest. Layout extraction and cited result pages checked. No independent experiment reproduction. Paper-linked [implementation](https://github.com/zmli6/ruler-si), public link returned HTTP 200; code not audited.

## 2. Key Contributions

- Calibrates detectable gains from paired score variance, applies early rejection and a learned stability gate, and carries unused evaluation tasks to uncertain comparisons. Final ranking uses a common initial harness and uncertainty penalty rather than only observed gain. [PDF pp. 3–5](https://arxiv.org/pdf/2612.43788v1#page=3)

## 3. Methodology and Architecture

Compare candidate and reference on the same tasks; estimate noise from early candidate comparisons. Reject when even the uncertainty-adjusted gain is too low; learn a stop threshold under calibrated risk control; spend shared task balance on close comparisons and retain the original acceptance rule when unresolved. Rank eligible candidates by an estimated lower confidence bound relative to H0. Compare four optimizers (Meta-Harness, SkillOpt, HarnessFix, TextGrad), four benchmarks (HotpotQA, HoVer, BFCL, WebShop) and Qwen3-14B / GPT-6 Luna. End-to-end search differs from fixed-candidate final selection and decision replay on reserved tasks. [PDF pp. 4–6](https://arxiv.org/pdf/2612.43788v1#page=4)

## 4. Key Results and Benchmarks

- End-to-end pooled gains on Qwen3-14B +5.96 pp vs original +5.54, GPT-6 Luna +7.79 vs +6.77; evaluation token ratio 0.65 on each, not total optimizer cost. Caption Table 1 says two independent runs while protocol text says three seeds; preserve discrepancy. [PDF pp. 6–7](https://arxiv.org/pdf/2612.43788v1#page=6)
- Decision replay captures 89% available positive gain at 0.55 original validation cost vs 87% at 1.00 for original, 68% at matched cost fixed sample. Recall 82.3%, false-acceptance 6.2%, versus 83.8% / 10.4% for fixed sample. Lower FAR gates lose more positives. [Table 2, PDF p. 8](https://arxiv.org/pdf/2612.43788v1#page=8)

## 5. Limitations and Future Work

Gate is validation-only, not an improved candidate generator; effect depends on candidate quality, noise type and existing budget. No universal calibration guarantee over shifted domains or repeatedly reused independent tests. Report decision replay separately from live end-to-end performance and distinguish token costs from task counts. [PDF p. 10](https://arxiv.org/pdf/2612.43788v1#page=10)

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/lu-2026-procedural-graphs-self-evolving-execution]], [[self-improving-agents/zhang-2026-self-harness-harnesses-that-improve]].

Adds budget-matched evidence for noise-adaptive validation. Potentially useful for domain-specific reward noise, while running independent protected outcomes remains necessary. [PDF pp. 6–10](https://arxiv.org/pdf/2612.43788v1#page=6)

## 7. Glossary

- Gain captured: retained positive improvement relative to an oracle.
- Paired gain: difference in scores on identical tasks.
