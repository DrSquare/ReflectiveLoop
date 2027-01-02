---
title: "Harness^2: Recursive Agent Harnessing for an Open World"
authors: "Ruiyao Xu; Yanfei Chen; Zhongying CuiZhu; Bhavana Dalvi Mishra; Yifei Ming; Han Yu; Rujun Han; Chen-Yu Lee; Tomas Pfister"
year: 2026
doi: "arXiv:2610.14224"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-02"
arxiv_version: "2610.14224v1"
pdf_pages: 37
pdf_sha256: "440be1f694f3b0fdfb8e612e9b2288ff0d8ab38641cfd1064fd77052ba360282"
---

## One-line Summary

A two-level frozen-model harnessing loop separately proposes general and domain-specific edits, probes them without correctness labels, and carries executable harness experience into later tasks.

## 1. Document Information

Exact [37-page pinned PDF](../papers/xu-2026-harness-2-recursive-agent-harnessing.pdf), 2610.14224v1, retrieved 2027-01-02; SHA-256 in manifest. All pages have text; key result pages checked visually. No benchmark reproduced. Paper-linked [implementation](https://github.com/google-research/harness2) and [project](https://harness2.github.io); both returned HTTP 200 on retrieval date; code not audited.

## 2. Key Contributions

The execution harness can change within a task, while a separate experience library changes the guidance available to the improver on future tasks. The two proposed edit scopes (invariant process versus domain mechanism) can be composed rather than forcing a choice. The stage instructions, decision rule and weights remain fixed. [PDF pp. 3–7](https://arxiv.org/pdf/2610.14224v1#page=3).

## 3. Methodology and Architecture

Eight editable components (prompt, guardrails, memory, skills, tool guidance, scripts, subagents and middleware) are mounted in OpenCode or Codex. For each task, start again from the common base harness; run it, propose two scoped variants, execute both with the same executor and environment, and compose based on behavioral contrasts rather than an external score. The improvement library stores the adopted tree and evidence-linked experience when supported; retrieval informs future proposals. Parallel budget k means k candidates per scope and k compositions (one population update); sequential k chains steps. For k>1 a blind selector picks an existing deliverable. Main evaluation uses two frozen executors, default Claude Opus 4.8 editor, three shuffled task streams per configuration, with domain-specific library directories and hidden benchmark grades. WorkBuddy-Bench covers code, web and office, JobBench reports 34 test tasks, LAB 100 test tasks with per-criterion pass rate. [PDF pp. 4–7, 19–21](https://arxiv.org/pdf/2610.14224v1#page=4).

## 4. Key Results and Benchmarks

- One step improves all 12 benchmark/configuration pairs versus the corresponding base. GLM-5/OpenCode WorkBuddy macro-average 64.2→75.7 (+11.5 points); Gemini 3.5 Flash/OpenCode JobBench 31.5→36.0 (+4.5); GLM-5/OpenCode LAB partial 59.6→71.4 (+11.8 percentage points). Parallel k=5 adds 2.9–3.9 WorkBuddy, 3.0–4.2 JobBench and 2.6–6.7 LAB points; extra inference compute is required. Gemini/Codex LAB one-step remains below Meta-Harness (75.6 vs 76.5). [Tables 1–2, PDF pp. 8–9](https://arxiv.org/pdf/2610.14224v1#page=8).
- At k=1 (Gemini/OpenCode), removing the scoped editors while keeping probe budget lowers WorkBuddy 77.5→74.6 and JobBench 36.0→32.3. Removing library access/update yields 74.4 and 34.2; removing composition yields 75.9 and 34.1. JobBench-derived library increases subsequent one-step WorkBuddy Code/Web/Office scores by 0.6/0.5/2.9 points over one-step without that imported experience. Larger k=5 library permits direct editing without new probes to exceed base by 0.9/4.4/5.1 points. [Table 3, Fig. 7, PDF pp. 10–11](https://arxiv.org/pdf/2610.14224v1#page=10).
- Cross-executor unchanged harness reuse also helps in tested WorkBuddy domains, e.g. GLM-5 Code 58.5→75.8 in Fig. 12; leave-one-out completed-library rerun improves scores but includes future-task entries and is retrospective rather than online. [PDF p. 24](https://arxiv.org/pdf/2610.14224v1#page=24).

## 5. Limitations and Future Work

Harness^2 evaluates benchmark streams with concealed labels, not an unrestricted real deployment with no independent evaluation. The experience library is mutable but not the stage logic or weights. Behavioral contrasts are not correctness proofs: shared wrong assumptions and blind selector errors can reverse progress (one selected deliverable scored 55 when another scored 95). Judges are partly model-based, some models also serve agent roles. Transfer is one JobBench→WorkBuddy experiment and cross-executor tests on two WorkBuddy domains; no universal domain generalization, independent replicated library-construction comparison across distant domains, or claim of monotonically improving outer algorithm. Figure 6 totals tokens before final submission, so later reflection costs also need accounting in lifecycle comparisons. [PDF pp. 5–7, 10–11, 19–21, 24–26](https://arxiv.org/pdf/2610.14224v1#page=24).

## 6. Related Work

[[concepts/procedural-self-improvement]], [[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/wu-2026-modularrsi-modular-and-generalizable-recursive]], [[self-improving-agents/tao-2026-skill-recursive-self-improvement-for]].

This is direct support for separating reusable improvement mechanisms and domain-specific adaptation: same-budget scoped proposals beat generic proposals, and imported improvement experience helps on a related target benchmark. It does not establish that every domain requires a separate architecture or that label-free selection is independently correct.

## 7. Glossary

- Propose–Probe–Compose: propose alternative harnesses, gather matched behavioral contrasts, then selectively integrate edits.
- Improvement library: executable adopted harnesses plus evidence-linked lessons, separate from each task’s starting harness.
- Partial: legal-benchmark per-criterion pass rate.
