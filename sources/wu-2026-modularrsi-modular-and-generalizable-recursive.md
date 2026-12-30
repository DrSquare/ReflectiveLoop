---
title: "ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement"
authors: "Siwei Wu; Jincheng Ren; Yizhi Li; Haau-Sing Li; Chengran Yang; Xudong Ma; Yuxuan Zhang; Weicheng Gu; Jian Yang; Riza Batista-Navarro; Chuanyi Zhang; Xianglong Liu; Ming Zhou; Bryan Dai; Chenghua Lin"
year: 2026
doi: "arXiv:2609.14857"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2609.14857v2"
pdf_pages: 28
pdf_sha256: "4f5592c3605821072842e7408e20d3b2c662cde5e1914f3be80239d186d8244f"
---

## One-line Summary

Modular harness evolution localizes credit assignment to five runtime functions; benchmark-disjoint evolution yields transfer across two related coding/terminal domains and three backbones.

## 1. Document Information

Exact [28-page pinned PDF](../papers/wu-2026-modularrsi-modular-and-generalizable-recursive.pdf), 2609.14857v2; retrieved 2026-12-30, SHA-256 recorded in manifest. Layout extraction and cited result pages checked. No independent experiment reproduction. Paper-linked [implementation](https://github.com/IQuestLab/ModularRSI), public link returned HTTP 200; code not audited.

## 2. Key Contributions

- Splits harness evolution into independently editable functional modules and reconciles them after local evolution. Contrast same-task successful and failed trajectories to identify recurring rather than single-example problems. [PDF pp. 3–5](https://arxiv.org/pdf/2609.14857v2#page=3)

## 3. Methodology and Architecture

Decomposes Terminus-2 into loop, tool use, observation management, context management and completion detection. The agent analyzes evidence batches, edits only the target module, records diffs and uses program checks, generalizability diff review and two sampled execution tasks as gates. Three epochs per module plus one integration epoch. Of 2,000 externally curated executable tasks, only 120 each in terminal- and SWE-related sets are used for evolution; 89 TerminalBench 2.0 and 500 SWE-Bench-Verified items are held out from evolution. Three runs per task distinguish mean accuracy, at-least-one success and all-three success. [PDF pp. 4–6](https://arxiv.org/pdf/2609.14857v2#page=4)

## 4. Key Results and Benchmarks

- DeepSeek-V4-Flash-Preview: terminal-related evolution raises TerminalBench accuracy 47.57 to 52.43 and SWE 73.40 to 75.80; SWE-related evolution gives SWE 76.40 and TerminalBench 49.44. Frozen terminal-evolved harness raises GLM-5.2 59.55 to 61.80 and MiniMax-2.5 41.57 to 44.94 on TerminalBench. [Tables 1–2, PDF p. 7](https://arxiv.org/pdf/2609.14857v2#page=7)
- At matched aggregate 16 evolution epochs and three trajectories per task, unrestricted nonmodular yields 46.44 and joint all-module 44.19 versus 52.43 modular and 47.57 no evolution. Removing validation gate yields 48.31; removing contrastive attribution 50.56. [Tables 3–5, PDF p. 8](https://arxiv.org/pdf/2609.14857v2#page=8)

## 5. Limitations and Future Work

Domain transfer is between closely related software and terminal tasks under a shared tool/runtime interface, not proof of universal transfer. Matching epochs and trajectories does not prove equal tokens or wall-clock; edits and generalization judgments rely on the same model. No learned editor or weight update. Test separate domain-specific scoring and module interactions before generalizing. [PDF pp. 6–9](https://arxiv.org/pdf/2609.14857v2#page=6)

## 6. Related Work

[[concepts/procedural-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/zhang-2026-harnesscompass-guiding-automatic-harness-evolution]], [[self-improving-agents/lee-2026-meta-harness-end-to-end]].

This strengthens evidence for transferable bounded harness mechanisms while narrowing claims that a larger edit space helps: localize changes and test their integration and transfer independently. [PDF pp. 7–8](https://arxiv.org/pdf/2609.14857v2#page=7)

## 7. Glossary

- Behavioral credit assignment: attribution from contrastive trajectories.
- Module integration: an extra epoch reconciling independently evolved code.
