# ParetoRSI-Gym — source review draft

**Historical intake draft (superseded by the December 30 reviewed source; see root catalog):** built from a text rendering of the pinned version (alphaXiv full-text service), not from the exact PDF. The exact PDF could not be downloaded in the drafting session (arxiv.org refused by the session's network policy), so no SHA-256, byte count or Git blob is recorded. Under AGENTS.md this draft cannot become a `sources/` or `wiki/` page until the exact PDF is retrieved and the citations below are re-checked against it. Page numbers below follow the rendering and should match 1-based PDF pages, but are unverified.

## One-line Summary

A benchmark where an agent searches Hugging Face for post-training data, fine-tunes a fixed base model with LoRA SFT, reads per-domain proxy scores and repeats for five rounds across five domains at once, with held-out generalization benchmarks the agent never sees.

## 1. Document Information

- **Identity:** Haojin Wang, Yangzhen Wu, Zeyi Chen (equal contribution) and six coauthors including Shangding Gu (corresponding) and Dawn Song; UIUC, UC Berkeley, Ohio State, University of Washington, Google. arXiv:2610.34386v1 [cs.LG], October 25, 2026. [p. 1](https://arxiv.org/abs/2610.34386v1)
- **Artifact:** exact PDF not retrieved; pin `2610.34386v1`.
- **Code:** linked from p. 2 footnote (not inspected, not reproduced).
- **Reading scope:** abstract, introduction, §2 design, §3.4 main results (Table 3), §4.1 trend analysis, limitations.

## 2. Key Contributions

- Moves agent-driven data curation from one benchmark score to a **five-domain score vector** (math, code, science, medical, finance). The agent is asked to advance the non-dominated frontier, not one coordinate. [pp. 2-4]
- Holds everything fixed except data: base model, toolset, SFT pipeline, budget. Only the written principles, data pool and model pool carry across rounds, and the principles have a fixed budget, so that budget bounds what the agent can learn between rounds. [p. 4]
- Separates **proxy feedback** (returned every round) from **generalization benchmarks** (never shown) and screens training data against evaluation items. [pp. 3-4]

## 3. Methodology and Architecture

Each round: plan and split budget, search and select datasets, commit entries with a stated reason, set the training config, fine-tune, benchmark, diagnose, and rewrite principles. The agent may restart from M0, branch from an earlier round or continue from the last one. Three agent systems (Claude Code, Codex, CheetahClaw) run on three base models (Qwen3-4B-Base, Ministral-3-3B-Base, Olmo-3-7B) for five rounds; proprietary systems use three seeds. [pp. 4, 7, 9]

## 4. Key Results and Benchmarks

- **Best system is a small gain.** Averaged over three base models and five domains, the proxy-best checkpoint gains +2.3 points (+9.2% relative) with Claude Code, +0.6 with Codex and −0.3 with CheetahClaw. The authors note the relative figure weights low-baseline cells heavily. [pp. 3, 7]
- **The +63% headline is partly format learning.** Medicine on Ministral-3-3B rises 23.65 → 38.46, but the base model often fails to end with an option letter, so part of the gain is answer format. [p. 8]
- **Later rounds undo earlier gains.** 24 of 45 domain-by-setup cells drop after the proxy-best round; in 7 of 9 configurations the proxy-best round is not the last. [pp. 3, 8]
- **One checkpoint cannot serve five domains.** In 43 of 45 cells the best round for a domain is not the round the agent selects, costing 2.0 points on average and up to 6.9. [p. 8]
- **Harness matters.** With the backbone fixed and only the harness varied, outcomes range from +4.3 to +0.2 points. [p. 3]
- **Agents keep their own data taste.** Two runs of the same agent overlap at 0.24 Jaccard on selected datasets, against 0.07 across agents. [p. 3]
- **Math regresses.** Most systems lose math points (e.g. −16.7 for CheetahClaw on Olmo-3-7B at proxy-best). [p. 7, Table 3]

## 5. Limitations and Future Work

Three agent systems and three 3B-7B base models; agent systems are moving targets; five English-only domains; LoRA SFT only. The domain-best row is an oracle, not a deliverable model. [pp. 8, 12]

## 6. Related Work

Positions itself against PostTrainBench, Curation-Bench, RSIBench-Data and Agent² RL-Bench, which lack a multi-domain objective or held-out generalization (Table 1, p. 3). Cites admitted papers [[hebbar-2026-sia-self-improving-ai]], [[zhang-2026-hyperagents]] and [[zhang-2025-darwin-godel-machine-open-ended]].

**Proposed synthesis links (on admission):** [[evaluating-self-improvement]] — proxy vs held-out gap, checkpoint selection and per-domain regression are evaluation evidence; [[self-improving-llm-agents]] — first data-curation loop in the wiki that changes weights rather than the harness. **Supersede check:** does not supersede any admitted page; it adds a weight-level counterpart to the harness-evolution results and a caution that harness choice changes outcomes even at fixed backbone.

## 7. Glossary

- **Proxy-best checkpoint:** the round with the highest mean proxy score, scored on the held-out benchmarks.
- **Domain best:** per-domain oracle across rounds; not one deployable model.
