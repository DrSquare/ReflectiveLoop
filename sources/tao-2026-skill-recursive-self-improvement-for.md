---
title: "Skill∞: Recursive Self-Improvement for Agent Skill Optimization"
authors: "Wangcheng Tao; Zhanglu Yan; Han Wu; Weng-Fai Wong"
year: 2026
doi: "arXiv:2610.35434"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2610.35434v1"
pdf_pages: 17
pdf_sha256: "3c621476715aa1aa7481b2ffd8bb88ad6fe49568d1583ad9885b955c776ec356"
---

## One-line Summary

An editable, reusable meta-skill governs the optimization of task skills and itself, with independent review and bounded candidate search. A direct comparator for the wiki’s self-editable improvement procedure question.

## 1. Document Information

[Exact PDF](../papers/tao-2026-skill-recursive-self-improvement-for.pdf), version 2610.35434v1; 17 pages and 473,727 bytes. Exact bytes retrieved December 30 and Poppler layout text extracted. Review covers the central method, empirical protocol, result tables and limitations; no independent experiment reproduced. [Paper-linked companion repository](https://github.com/taowangcheng/Skill-Infinity); no independent reproduction performed.

## 2. Key Contributions

The same meta agent follows a skill package that encodes the search process and treats either a task skill or the meta-skill itself as an editable target. This makes the improvement procedure an artifact rather than an immutable prompt; the independent reviewer remains a boundary. [PDF pp. 3–5](https://arxiv.org/pdf/2610.35434v1#page=4)

## 3. Methodology and Architecture

The meta-skill tells a meta agent to read archive evidence, diagnose rollouts, make one or two child candidates, evaluate them, submit to an independent reviewer, then stop or select a parent within budget. Reviewer rejects no-op, unused or unusable modifications and checks that essential meta-skill responsibilities survive. Native skill discovery means activation description is itself optimized; no prompt injection of a skill. Refine the meta-skill across optimization tasks from multiple domains, then reuse it on separately optimized task skills. Main setting Codex CLI GPT-6 Luna high reasoning and Harbor; four candidates per task skill cap, five independent task trials; SkillsBench has 83 tasks, with shared skill across three math problems. [PDF pp. 4–6](https://arxiv.org/pdf/2610.35434v1#page=6)

## 4. Key Results and Benchmarks

- SkillsBench Table 1: 60.7% avghttps://arxiv.org/pdf/2610.35434v1#page=5 vs 56.4% human-curated, 54.5% SkillEvolver, 55.9% with the seed meta-skill (no self-improvement). Thus +4.8 points for self-improvement vs this specific ablation, not the full 15.2-point no-skill comparison. Per-domain outcomes are mixed (Finance 26.7 vs human 37.8; Math 92 vs 40). [PDF p. 7](https://arxiv.org/pdf/2610.35434v1#page=7)
- Reported mean speedup 1.62 vs 1.18 SkillEvolver against no-skill reference; do not interpret runtime speedup as full optimization-budget savings. Refined meta-skill creation costs 8.7M input and 66k output tokens, amortized across later task-skill optimizations. [PDF pp. 7–8](https://arxiv.org/pdf/2610.35434v1#page=8)
- Portability tests report 66.5% with GPT-5.6 Luna and 56.9% with OpenCode; compare same harness/model reference as paper, not cross-setting scores as causal gains. [PDF p. 7](https://arxiv.org/pdf/2610.35434v1#page=7)

## 5. Limitations and Future Work

The base LLM is frozen and the six-step search machinery remains subject to independent review and fixed budget. Main benchmark tasks and meta-optimization tasks use specific seed and evaluation procedures; no independent repeated meta-optimization estimate establishes indefinite recursive gains. It is not CoSkill-style weight co-training, nor an unconstrained self-editable verifier. [PDF pp. 6–9](https://arxiv.org/pdf/2610.35434v1#page=9)

## 6. Related Work

[[self-improving-agents/zhang-2026-hyperagents]] is a more general editable meta-agent comparator; [[self-improving-agents/feng-2026-coskill-joint-reinforcement]] updates role weights. Skill∞ narrows the novelty of modifiable skill-optimization procedures; joint role training and matched cross-task transfer are still open. [[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]].

## 7. Glossary

- Meta-skill: editable procedure for improving other skills and itself.
- Native skill discovery: standard skill loading via the harness, including activation metadata.
