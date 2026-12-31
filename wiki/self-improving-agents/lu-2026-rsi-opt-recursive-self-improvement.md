---
title: "RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training"
authors: "Binghang Lu; Yige Sun; Guang Lin"
year: 2026
doi: "arXiv:2610.32026"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-31"
arxiv_version: "2610.32026v1"
pdf_pages: 19
pdf_sha256: "90da3d040ce363f3b59a2838ddd5dae18d286f9ac8b0031211beb9ac49b12283"
---

## Summary

A meta-agent evolves executable optimizer knowledge across model-training runs; the same policy helps some receiving LLMs while regressing on others.

[Source review](../../sources/lu-2026-rsi-opt-recursive-self-improvement.md) · [Exact PDF](../../papers/lu-2026-rsi-opt-recursive-self-improvement.pdf) · [Pinned version](https://arxiv.org/pdf/2610.32026v1).

## Key Contributions

The transferable artifact is a prompt, procedure playbook, tested optimizer-code library and decision cadence. The outer meta-agent reviews training histories and CPU proxy experiments; it rewrites the policy, not its own improvement mechanism. [PDF pp. 3–6](https://arxiv.org/pdf/2610.32026v1#page=3).

## Methodology and Architecture

Five generations on three single-GPU evolution tasks; nine tasks total, three held-out ML and three PDE. In-run model receives scheduled loss/diagnostic observations and changes optimizer code with data, model architecture and update budget fixed. Archive retains policies and re-evaluates leaders; final metrics use three fresh seeds, static recipe five. The evolved artifact is used unchanged with other controller LLMs. [PDF pp. 3–9](https://arxiv.org/pdf/2610.32026v1#page=6).

## Results

- Table 3: Opus 5.5 evolution-suite summary +10.48 to +14.33; held-out aggregate +5.22 to +4.87 despite four of six task means improving. Same evolved policy raises GPT-5.5 held-out −0.36 to +3.11 and GPT-6.1 +0.80 to +4.30. These are descriptive task-balanced raw-space standardized scores, not percentage points. [PDF pp. 10–11](https://arxiv.org/pdf/2610.32026v1#page=10)
- Burgers relative error improves ~2.7× with Opus and ~8.8× with GPT-6.1, but GPT-6.1 LSTM loss worsens. Opus held-out ML score peaks early; later policy specializes. Online decisions contribute to unseen-task results; unedited library alone can fail. [PDF pp. 11–15](https://arxiv.org/pdf/2610.32026v1#page=11).

## Limitations

Three evolution tasks, few seeds, single GPU and short training; scores can be dominated by low static variability. No matched-budget independent-from-generation-zero control; cannot isolate inheritance or archive contribution. Historical exposure to held-out task description and exclusion of exposed descendants do not guarantee no indirect exposure. Full outer CPU/GPU/API costs and stronger static controls needed. [PDF pp. 15–16](https://arxiv.org/pdf/2610.32026v1#page=15).

## Related Papers

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Strengthens model-by-task transfer interaction: a reusable optimizer is not a uniformly useful optimizer, and the consumed artifact differs from the ability to improve future artifacts. Relate to ParetoRSI-Gym and HarnessForge. [Pinned paper](https://arxiv.org/pdf/2610.32026v1).
