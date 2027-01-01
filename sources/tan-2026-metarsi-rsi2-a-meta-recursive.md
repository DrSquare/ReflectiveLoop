---
title: "MetaRSI / RSI2: A Meta-Recursive Self-Improving System for Recursive Self-Improving Systems Themselves"
authors: "Zihan Tan; Leixin Sun; Zitong Shi; Yitao Liu; Jiajun Wu; Nathaniel Brooks; et al."
year: 2026
doi: "arXiv:2609.06396"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-01"
arxiv_version: "2609.06396v2"
pdf_pages: 47
pdf_sha256: "ca47df66e6b15860a651e053c28aabc1d31ad480dfd5a5cd99ec25fad12188d7"
---

## One-line Summary

MetaRSI composes typed data, harness and model updates under a scheduler that itself can be revised; reports better multi-term gains while both paths still plateau.

## 1. Document Information

Exact [47-page pinned PDF](../papers/tan-2026-metarsi-rsi2-a-meta-recursive.pdf), 2609.06396v2, retrieved 2027-01-01; SHA-256 in manifest. All pages extracted and cited key result pages visually checked. No independent replication. Paper-linked [RSI-Harness code](https://github.com/CosmosMind-ai/RSI-Harness) and [Hugging Face](https://huggingface.co/CosmosMind/RSI-Harness); access check in log, no implementation audit.

## 2. Key Contributions

Shared loop kernel and typed artifacts let data, harness and model operators compose. Middle-level policy chooses order and revises proposal policy of each operator; outer meta-agent edits scheduler instructions across terms. Evaluator, sealed dataset and release gate remain outside mutable surfaces. [PDF pp. 14–20](https://arxiv.org/pdf/2609.06396v2#page=18).

## 3. Methodology and Architecture

Self-hosted Qwen3.5-35B-A3B, same base/harness/toolset and equal per-term budget, bounded LoRA recipe search; target model occupies all model-driven roles and external verifier supplies success. Sealed Terminal-Bench 2.1, SWE-bench Pro, GPQA-D-hard100 and AIME; five outer seeds for Table 3. Separately API-only frontier route D/H (no writable weights). [PDF pp. 21–22, 24](https://arxiv.org/pdf/2609.06396v2#page=21).

## 4. Key Results and Benchmarks

- One term mean +10.9 points over frozen, +3.6 over fixed D→M→H and static router (+7.3); harness-only +6.6. All four sealed benchmarks improve. [Table 3, PDF p. 22](https://arxiv.org/pdf/2609.06396v2#page=22).
- Same target and per-term budget, term-two common-system comparison +7.2 vs +4.9 for meta-updated versus original improver; five-term cumulative +26.2 vs +20.7, later gains decay in both to +1.4 vs +0.7. Table 4 policy retention 68 vs 38%. Six API models report Terminal-Bench mean +11.3 over three terms with diminishing +7.3/+2.8/+1.2. [PDF pp. 24–25](https://arxiv.org/pdf/2609.06396v2#page=24).

## 5. Limitations and Future Work

Reported meta-improver comparison is on one model and the same four standardized domains; no broad independently replicated cross-domain scheduler transfer or open-ended capability growth. Conceptual extension to less-verifiable science/physical domains is not corresponding experimental evidence. Protected eval is a design constraint, not proof against all adaptive reuse. [PDF pp. 20–25, 26–29](https://arxiv.org/pdf/2609.06396v2#page=26).

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[concepts/procedural-self-improvement]].

Strengthens direct test of revisable orchestration with typed write boundaries; narrows universal RSI claim to verifier-supported tasks and observed finite horizon. Compare Hyperagents, CoSkill and AIDE². [Pinned paper](https://arxiv.org/pdf/2609.06396v2).

## 7. Glossary

- Data/Harness/Model-RSI: typed operators writing different state surfaces.
- Term: budgeted sequence of operator or policy edits.
