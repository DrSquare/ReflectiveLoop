---
title: "ParetoRSI-Gym: Can AI Agents Improve Language Models Across Multiple Domains?"
authors: "Haojin Wang; Yangzhen Wu; Zeyi Chen; Jian Xie; Jiaying Ye; Lili Meng; Shuyun Tang; Shangding Gu; Dawn Song"
year: 2026
doi: "arXiv:2610.34386"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2610.34386v1"
pdf_pages: 29
pdf_sha256: "9a96363502b2f9191f31b2e38c6573ffb0d8ad13e91a6412035678e1fb05cd2c"
---

## One-line Summary

A benchmark where an agent searches Hugging Face for post-training data, fine-tunes a fixed base model with LoRA SFT, reads per-domain proxy scores and repeats for five rounds across five domains at once, with held-out generalization benchmarks the agent never sees.

## 1. Document Information

- **Identity:** Haojin Wang, Yangzhen Wu, Zeyi Chen (equal contribution) and six coauthors including Shangding Gu (corresponding) and Dawn Song; UIUC, UC Berkeley, Ohio State, University of Washington, Google. arXiv:2610.34386v1 [cs.LG], October 25, 2026. [p. 1](https://arxiv.org/pdf/2610.34386v1#page=1)
- **Artifact:** [exact pinned PDF](../papers/wang-2026-paretorsi-gym-can-ai-agents.pdf), 29 pages, 1,632,984 bytes, SHA-256 `9a96363502b2f9191f31b2e38c6573ffb0d8ad13e91a6412035678e1fb05cd2c`. Retrieved and layout-extracted December 30; main result tables and cited protocol text checked against the pinned PDF. No experiment reproduced.
- **Code:** [paper-linked repository](https://github.com/haojinw0027/ParetoRSI-GYM); implementation not independently reproduced.
- **Reading scope:** abstract, introduction, §2 design, §3.4 main results (Table 3), §4.1 trend analysis, limitations.

## 2. Key Contributions

- Moves agent-driven data curation from one benchmark score to a **five-domain score vector** (math, code, science, medical, finance). The agent is asked to advance the non-dominated frontier, not one coordinate. [pp. 2-4](https://arxiv.org/pdf/2610.34386v1#page=2)
- Holds everything fixed except data: base model, toolset, SFT pipeline, budget. Only the written principles, data pool and model pool carry across rounds, and the principles have a fixed budget, so that budget bounds what the agent can learn between rounds. [p. 4](https://arxiv.org/pdf/2610.34386v1#page=4)
- Separates **proxy feedback** (returned every round) from **generalization benchmarks** (never shown) and screens training data against evaluation items. [pp. 3-4](https://arxiv.org/pdf/2610.34386v1#page=3)

## 3. Methodology and Architecture

Each round: plan and split budget, search and select datasets, commit entries with a stated reason, set the training config, fine-tune, benchmark, diagnose, and rewrite principles. The agent may restart from M0, branch from an earlier round or continue from the last one. Three agent systems (Claude Code, Codex, CheetahClaw) run on three base models (Qwen3-4B-Base, Ministral-3-3B-Base, Olmo-3-7B) for five rounds; proprietary systems use three seeds. [pp. 4, 7, 9](https://arxiv.org/pdf/2610.34386v1#page=4)

## 4. Key Results and Benchmarks

- **Best system is a small gain.** Averaged over three base models and five domains, the proxy-best checkpoint gains +2.3 points (+9.2% relative) with Claude Code, +0.6 with Codex and −0.3 with CheetahClaw. The authors note the relative figure weights low-baseline cells heavily. [pp. 3, 7](https://arxiv.org/pdf/2610.34386v1#page=3)
- **The +63% headline is partly format learning.** Medicine on Ministral-3-3B rises 23.65 → 38.46, but the base model often fails to end with an option letter, so part of the gain is answer format. [p. 8](https://arxiv.org/pdf/2610.34386v1#page=8)
- **Later rounds undo earlier gains.** 24 of 45 domain-by-setup cells drop after the proxy-best round; in 7 of 9 configurations the proxy-best round is not the last. [pp. 3, 8](https://arxiv.org/pdf/2610.34386v1#page=3)
- **One selected checkpoint rarely matches per-domain hindsight optima.** Despite full per-domain proxy feedback and Pareto-set selection, in 43 of 45 cells the hindsight best round on held-out benchmarks differs from the single agent-selected round (2.0 points mean gap, up to 6.9). The oracle can pick different rounds using test outcomes, so this is neither an aggregate-only-feedback ablation nor evidence that independently trained models necessarily win. [p. 8](https://arxiv.org/pdf/2610.34386v1#page=8)
- **Harness matters.** With the backbone fixed and only the harness varied, outcomes range from +4.3 to +0.2 points. [p. 3](https://arxiv.org/pdf/2610.34386v1#page=3)
- **Agents keep their own data taste.** Two runs of the same agent overlap at 0.24 Jaccard on selected datasets, against 0.07 across agents. [p. 3](https://arxiv.org/pdf/2610.34386v1#page=3)
- **Math regresses.** Most systems lose math points (e.g. −16.7 for CheetahClaw on Olmo-3-7B at proxy-best). [p. 7, Table 3](https://arxiv.org/pdf/2610.34386v1#page=7)

## 5. Limitations and Future Work

Three agent systems and three 3B-7B base models; agent systems are moving targets; five English-only domains; LoRA SFT only. The domain-best row is an oracle, not a deliverable model. [pp. 8, 12](https://arxiv.org/pdf/2610.34386v1#page=8)

## 6. Related Work

Positions itself against PostTrainBench, Curation-Bench, RSIBench-Data and Agent² RL-Bench, which lack a multi-domain objective or held-out generalization (Table 1, p. 3). Cites admitted papers [[hebbar-2026-sia-self-improving-ai]], [[zhang-2026-hyperagents]] and [[zhang-2025-darwin-godel-machine-open-ended]].

**Synthesis links:** [[evaluating-self-improvement]] — proxy vs held-out gap, checkpoint selection and per-domain regression are evaluation evidence; [[self-improving-llm-agents]] — weight-level data-curation counterpart to existing harness and policy adaptation. **Supersede check:** does not supersede any admitted page; it adds a weight-level counterpart to the harness-evolution results and a caution that harness choice changes outcomes even at fixed backbone.

## 7. Glossary

- **Proxy-best checkpoint:** the round with the highest mean proxy score, scored on the held-out benchmarks.
- **Domain best:** per-domain oracle across rounds; not one deployable model.
