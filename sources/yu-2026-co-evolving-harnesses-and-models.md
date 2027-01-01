---
title: "Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails"
authors: "Zhou Yu; Bin Bi; Shiva Kumar Pentyala; Shubham Mehrotra; Sougata Chaudhuri; Shilpa Bhagavath; Zeyuan Chen; Ran Xu; James Zhu; Sitaram Asur; Phil L Mui"
year: 2026
doi: "arXiv:2609.09134"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-01"
arxiv_version: "2609.09134v2"
pdf_pages: 13
pdf_sha256: "f2dd896e60f316cecbfb9bbf4382ce710bf19b2076b8a34c048d73a2823d7095"
---

## One-line Summary

Expert imitation under a student-evolved harness degrades success, whereas execution-verified localized correction improves six non-ceiling tasks; the revised report adds matched self-training and deterministic failure-label controls.

## 1. Document Information

[Exact PDF](../papers/yu-2026-co-evolving-harnesses-and-models.pdf), [pinned v2](https://arxiv.org/pdf/2609.09134v2). Updated from v1 on 2027-01-01; 13-page exact v2, predecessor hash ae8b8973f7964fca32b192fe3166ac66edb1afb78ad2b5212ec33b892a25cc34 remains in Git history. Material changes: execution-verified correction, loss mask, validation selection, six-task outcome and matched self-training control; deterministic all-run failure categories and clarified denominators replace v1 failure-conditioned judge shares. Old v1 numbers are version-specific and are not current results. No official paper implementation verified, no replication.

## 2. Key Contributions

Separate upward harness reuse from student post-training. Whole-trajectory imitation shifts planning and can negate scaffold improvements; a designed MLE pipeline corrects individual student-visited turns without modifying the outer improver. Sequential adaptation only. [PDF pp. 4–7](https://arxiv.org/pdf/2609.09134v2#page=4).

## 3. Methodology and Architecture

Seven enterprise tasks, 100 instances each (20 train,20 validation,60 test), Gemini-3.1-Pro-preview proposer, Qwen3-Coder-30B-A3B executor, GEPA-style harness search (three seeds, $20 each, 600s rollout); retain best validation harness across seeds. Direct DB actions disallowed where MCP required. LoRA SFT two epochs, rank 16/64 and recipe selected on validation, fixed test. Full teacher imitation uses successful teacher and student trajectories. For correction MLE localizes a failed student turn, samples three expert replacements, retains only ones from which the student completes the task; loss on corrected turn, up to 400 verified turns plus 50 own passing rollouts. Three tasks explore variants selected on validation. Matched row-count self-training repeats the same successes without expert tokens. [PDF pp. 4, 6–7, 10–11](https://arxiv.org/pdf/2609.09134v2#page=10).

## 4. Key Results and Benchmarks

- Seven Qwen tasks, Table 1: base 29.2%, evolved 78.0%, full imitation under evolved 63.1% (−14.9 pp), imitation under base 35.7% (+6.5). Gemini on its own base 84.4→93.6% using Qwen harness, but payroll/budget decline; Gemma WebArena only 46.7→55.6 after evolution→41.1 after imitation. [PDF pp. 4–6](https://arxiv.org/pdf/2609.09134v2#page=5).
- Revised correction arm excludes near-ceiling browser automation (97.3%), six-task evolved reference 74.8→83.0% (+8.2 pp, reported Welch p<0.01), all six improve; matched self-training 75.7 (+0.9, not significant), correction +7.3 vs self-training (reported p<0.001). Not comparable directly to v1 seven-task 79.7%: updated recipe and different denominator. [PDF pp. 5, 7, 11](https://arxiv.org/pdf/2609.09134v2#page=7).
- Revised Table 3: planning defects as a share of ALL runs on three tasks, evolved base 2.2%, imitation 12.2%, correction 0.6%; domain knowledge errors 9.8,11.9,6.9. Labels now computed by deterministic trace/workspace/scorer rules, not LLM-assigned; blinded LLM mapping check 92% agreement for missing knowledge vs other (κ=.64), seven-category 74.7%. Anomaly correction failure-analysis variant differs from Table 1 arm. Newcombe intervals are per task/training draw, not independent harness searches. [PDF pp. 6–7, 11–12](https://arxiv.org/pdf/2609.09134v2#page=11).

## 5. Limitations and Future Work

Do not infer recipe universally safe from six selected non-ceiling tasks, multiple training draws on same splits and one Gemma replication; Welch test is not a paired item-level test. Failure categories chosen after inspecting runs, sensitivity and blind check support labels but do not isolate planning causally. Variant difference limits mechanism attribution. No randomized turn-localization control, cross-domain learned-editor transfer or repeated co-evolution curve. Under-one-hour training cost excludes harness search, teacher generation/verification and test costs. Joint RL/update-aware harness design are future work. [PDF pp. 6–7, 10–12](https://arxiv.org/pdf/2609.09134v2#page=7).

## 6. Related Work

[[hebbar-2026-sia-self-improving-ai]] and [[gao-2026-experience-funnel-a-state-policy]] compare harness/policy state; [[feng-2026-coskill-joint-reinforcement]] trains editing roles whereas this procedure is fixed. [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]], [[concepts/evaluating-self-improvement]], [[questions/does-a-modifiable-meta-procedure-improve-skill-library-co-training]].

## 7. Glossary

- Model-harness fit: compatibility with scaffold assumptions.
- On-policy correction: expert edit at a student-visited state used for supervised training.
- SEM: standard error of reported mean.
