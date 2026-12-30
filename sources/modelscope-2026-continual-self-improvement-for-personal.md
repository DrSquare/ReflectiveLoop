---
title: "Continual Self-Improvement for Personal Agents"
authors: "ModelScope"
year: 2026
doi: "arXiv:2612.46397"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2612.46397v1"
pdf_pages: 21
pdf_sha256: "b5b7947ae531c4e1cd5908a42ea88412f0202600f62dd98a5377c049d80e7bd5"
---

## One-line Summary

Shared proposer/solver GRPO learns from executable self-generated tasks, with separate personal history adaptation; mean gains coexist with domain and individual regressions.

## 1. Document Information

Exact [21-page pinned PDF](../papers/modelscope-2026-continual-self-improvement-for-personal.pdf), 2612.46397v1; retrieved 2026-12-30, SHA-256 recorded in manifest. Layout extraction and cited result pages checked. No independent experiment reproduction. Paper-linked [implementation](https://github.com/modelscope/twinkle/tree/main/cookbook/rsi), public link returned HTTP 200; code not audited.

## 2. Key Contributions

- Artifact-first task generation checks verifiers before writing the task statement; coverage-seeded curriculum and difficulty/novelty rewards address familiar-task collapse. Separate private adapter/router study tests prediction of later preferences from past history. [PDF pp. 3–8](https://arxiv.org/pdf/2612.46397v1#page=3)

## 3. Methodology and Architecture

One policy generates and solves tasks in resettable tool-equipped sandboxes. Knowledge trees, embedded seed sampling, and optional user context condition tasks; a separate API model drafts a Python verifier against a built artifact and mutation testing filters it. Eight solver attempts drive difficulty reward peaking at two successes; novelty distinguishes proposals. Joint group-relative optimization updates proposer and solver; experimental Memory Pendant is a frozen pretrained decoder mixed at token level by a learned router. Separate personalization fits low-rank adapters to observed history labels with KL rollback, not the main data-free proposer/solver training. [PDF pp. 4–8, 10](https://arxiv.org/pdf/2612.46397v1#page=4)

## 4. Key Results and Benchmarks

- Across ten equally weighted math, knowledge and coding benchmarks, Qwen3 instructed 4B +1.73 pp (72.35 to 74.08), 8B +0.94, 14B +0.75. HumanEval 4B 78.66 to 84.15. BIRD falls at all three scales; separately reported retrieval changes vary, so average gain is not universal. [Tables 1, 7, PDF pp. 9, 15](https://arxiv.org/pdf/2612.46397v1#page=9)
- PersonalWAB 2,000 questions for 100 held-out users, profile/history/topics 4B 38.10 to 40.45 question-weighted after shared other-user training. Private within-user SFT paired user-weighted 37.70 to 41.03 (+3.33 pp, bootstrap 95% CI [1.47, 5.28]); 57 improved, 9 tied, 34 declined; 28 rollbacks included. Different denominators preclude direct comparison of both gains. [Table 2/Fig 4, PDF p. 10](https://arxiv.org/pdf/2612.46397v1#page=10)

## 5. Limitations and Future Work

Task-free means no pre-collected question/solution set for main loop, not no external inputs or verifier model. Mean outcomes do not establish individual improvement or held-out new-domain guarantees. Preference benchmark is four-option older history to later product prediction, not independent live user satisfaction. Full-parameter SFT on successful generated trajectories had nine declines and two gains among 12 scores, so filtering success alone is insufficient. [PDF pp. 10, 15–16](https://arxiv.org/pdf/2612.46397v1#page=15)

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/wang-2026-paretorsi-gym-can-ai-agents]], [[self-improving-agents/zhang-2026-memdist-memory-guided-self-distillation]].

Adds empirical evidence of heterogeneous transfer and personalization: common policy optimization can improve averages while some domains/users regress; context and individual history labels provide separate signals. This supports domain- and user-aware validation, not a proof of separately trained RSI per domain. [PDF pp. 9–10, 15](https://arxiv.org/pdf/2612.46397v1#page=10)

## 7. Glossary

- Artifact-first verification: construct a solution before creating/validating its checker.
- KL rollback: discard an update exceeding a policy-divergence threshold.
