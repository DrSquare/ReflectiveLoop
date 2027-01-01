---
title: "Learning to Evolve: Skill-Policy Co-Evolution for Self-Evolving Agents"
authors: "Xingyuan Hua; Sheng Yue; Yuyao Wang; Ju Ren"
year: 2026
doi: "arXiv:2612.32082"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-01"
arxiv_version: "2612.32082v1"
pdf_pages: 47
pdf_sha256: "1c01fe6b169b3153da94a1f6ac00ef87952e37b711f9520809d7c1c67a3d5996"
---

## One-line Summary

SCALE co-trains the skill extractor and solver with a trajectory-distribution transport surrogate to reward skills for longer-term evolution rather than immediate improvement.

## 1. Document Information

Exact [47-page pinned PDF](../papers/hua-2026-learning-to-evolve-skill-policy.pdf), 2612.32082v1, retrieved 2027-01-01; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. No official implementation link verified.

## 2. Key Contributions

Immediate skill-induced score difference can create conflicting gradients with solver training. Learn a skill-conditioned velocity field over fixed trajectory representations, simulate its repeated push-forward, and reward closeness to reward-reweighted target using Wasserstein distance. This changes the extracted skill quality objective in addition to policy weights. [PDF pp. 4–7](https://arxiv.org/pdf/2612.32082v1#page=5).

## 3. Methodology and Architecture

Sample unconditioned and skill-conditioned trajectories from shared agent; train flow-matching predictor, simulate skill-conditioned transport until a tolerance, construct target from group-advantage reweighting with deviation constraint. Optimize extraction against negative Wasserstein distance and internalize guidance via on-policy self-distillation. Compare GRPO, ReSkill, Skill-SD, SDAR, OPID, SEED across nine benchmarks and Qwen3.5 2B–397B family. [PDF pp. 5–9, 18](https://arxiv.org/pdf/2612.32082v1#page=7).

## 4. Key Results and Benchmarks

- Table 3 9B GAIA base 55.1, strongest comparator 72.3, SCALE 81.7 (+9.4 points); OSWorld base 41.8, strongest 53.8, SCALE 61.4. At 35B SWE-bench 54.6 base, 60.0 strongest, 78.6 SCALE. “Improve” column reports relative increase in gain, not accuracy points. [PDF p. 24](https://arxiv.org/pdf/2612.32082v1#page=24).
- EdgeBench 397B at 2h vs 12h scientific 19.6→38.3, systems 40.5→65.5, math 15.6→37.0; frontier comparisons do not match a 12h interaction budget. [Table 1, PDF p. 8](https://arxiv.org/pdf/2612.32082v1#page=8).

## 5. Limitations and Future Work

Velocity field is learned from finite representations and extrapolation is the central limitation; stationary trajectory proxy does not establish actual long-run updates or convergence. Results span benchmarks within a training method, not frozen cross-domain improver transfer; full flow-field compute and inference-budget accounting needed. Paper self-labels ICLR 2027; venue status not independently verified. [PDF pp. 9–10](https://arxiv.org/pdf/2612.32082v1#page=10).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Relevant learned skill extractor/solver co-evolution comparator for CoSkill and MemDist; reward the quality of the evolved policy, not a large gap from a degraded baseline. No independent common-start transfer test of a learned outer optimizer. [Pinned paper](https://arxiv.org/pdf/2612.32082v1).

## 7. Glossary

- Skill-induced velocity field: learned vector field approximating movement of encoded trajectory distributions.
- Wasserstein reward: negative distance to reward-weighted target.
