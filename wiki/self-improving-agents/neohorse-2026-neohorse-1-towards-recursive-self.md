---
title: "NeoHorse-1: Towards Recursive Self-Improvement via Agentic Post-Training with Routing Harness"
authors: "NeoHorse Team"
year: 2026
doi: "arXiv:2609.08183"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-02"
arxiv_version: "2609.08183v2"
pdf_pages: 30
pdf_sha256: "9416761f8c85d3b09d0e2a2a6a180676ebed696b268871ea1a31971856e4bd27"
---

## Summary

NeoHorse-1 converts production routing signals and tool-interaction trajectories into staged post-training data, showing a single-pass benefit without demonstrating repeated improvement.

[Source review](../../sources/neohorse-2026-neohorse-1-towards-recursive-self.md) · [Exact PDF](../../papers/neohorse-2026-neohorse-1-towards-recursive-self.pdf) · [Pinned version](https://arxiv.org/pdf/2609.08183v2).

## Key Contributions

A serving harness records demand predictions, selected service tier, and ensuing interaction outcomes separately; user-turn records retain reasoning, tool calls, and context. A structured admission filter and capability-guided allocation turn these traces into a training mix. [PDF pp. 5–9](https://arxiv.org/pdf/2609.08183v2#page=5).

## Methodology and Architecture

Mask all non-assistant and historical spans in SFT. Soft routing scores proxy capability demand, not sample weights or verified difficulty. Schedule roughly equal thirds from lower to higher score while retaining lower-score examples in later stages; use the same starting-context schedule for on-policy distillation with fixed teacher on student prefixes. [PDF pp. 9–12](https://arxiv.org/pdf/2609.08183v2#page=9).

## Results

- Qwen3.5-4B comparison under the same routing-labeling schedule, optimizer, seed, packing and evaluation, closely matched training budgets: routing-harness data mean 70.57 vs 64.32 for Toucan synthetic tool data (+6.26 points across five benchmarks), including HumanEval +8.54 and tau2-Bench +11.31. [Table 3, PDF p. 17](https://arxiv.org/pdf/2609.08183v2#page=17).
- Across nested subsets of the ranked routing pool, five-benchmark mean 69.31 base to 71.45 largest scale; this is a development-suite curve, not a subsequent-generation test. [Fig. 7, PDF p. 17](https://arxiv.org/pdf/2609.08183v2#page=17).

## Limitations

Data source comparison is not an isolated curriculum or routing-effect ablation; sequence composition differs and budgets are closely, not exactly, matched. Single pass of the improvement loop; router calibration, training of router and accumulation across multiple generations are future work. [PDF pp. 17, 19–20](https://arxiv.org/pdf/2609.08183v2#page=20).

## Related Papers

[[overviews/self-improving-llm-agents]], [[concepts/evaluating-self-improvement]], [[self-improving-agents/yu-2026-co-evolving-harnesses-and-models]].

Adds a practical bridge from serving observations to post-training; distinguish demand proxy from actual deficiency and separately test the next data-selection policy after updating the model. The single pass cannot establish recursive acceleration.
