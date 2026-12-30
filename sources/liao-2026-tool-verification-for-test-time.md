---
title: "Tool Verification for Test-Time Reinforcement Learning"
authors: "Ruotong Liao; Nikolai Röhrich; Xiaohan Wang; Yuhui Zhang; Yasaman Samadzadeh; Volker Tresp; Serena Yeung-Levy"
year: 2026
doi: "arXiv:2603.02203"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2603.02203v2"
pdf_pages: 16
pdf_sha256: "8ddc3aecdfe1e04790cdb254bd2bd565e9146e3b7db88edccd1baa2260a6c5e1"
---

## One-line Summary

Test-time RL on unlabeled problems normally rewards the majority answer; T3RL has a small verifier model write and run Python (or SMT) checks on each rollout and gives verified rollouts more vote weight, so a popular wrong answer is less likely to become the training label.

## 1. Document Information

- **Identity:** Ruotong Liao, Nikolai Röhrich (equal contribution), Xiaohan Wang, Yuhui Zhang, Yasaman Samadzadeh, Volker Tresp, Serena Yeung-Levy; LMU Munich, Stanford, MCML. arXiv:2603.02203v2 [cs.AI], August 26, 2026 (v1 was earlier). [p. 1](https://arxiv.org/pdf/2603.02203v2#page=1)
- **Artifact:** [exact pinned PDF](../papers/liao-2026-tool-verification-for-test-time.pdf), 16 pages, 1,206,308 bytes, SHA-256 `8ddc3aecdfe1e04790cdb254bd2bd565e9146e3b7db88edccd1baa2260a6c5e1`. Retrieved and layout-extracted December 30; main result tables and cited protocol text checked against the pinned PDF. No experiment reproduced.
- **Code:** [paper-linked repository](https://github.com/mayhugotong/T3RL); implementation not independently reproduced.
- **Reading scope:** abstract, §§1, 3.2, 4-7, Appendices A-C.

## 2. Key Contributions

- Names **false-popular mode collapse**: majority-vote pseudo-labels reward a frequent wrong answer, and RL then makes it more frequent. The unverified majority is wrong on 25.85% of MATH-500, 46.07% of AMC and 73.33% of AIME 2024 questions. [p. 4, Fig. 4](https://arxiv.org/pdf/2603.02203v2#page=4)
- Verification-weighted voting with weight ω on verified rollouts; ω = 1 is plain TTRL, ω → ∞ is hard filtering. [pp. 4, 8](https://arxiv.org/pdf/2603.02203v2#page=4)
- Frames test-time RL as **verified online data synthesis**. [p. 10](https://arxiv.org/pdf/2603.02203v2#page=10)

## 3. Methodology and Architecture

Verifier (Qwen-2.5-Coder 0.5B-7B, or the policy itself) translates a rollout into Python that recomputes the answer from the problem; a sandbox runs it; the verifier returns a validity flag. GRPO, 64 rollouts for labels downsampled to 32 for training, 8 A100s. Five backbones from 1B to 4B. [pp. 4, 6-7, 14](https://arxiv.org/pdf/2603.02203v2#page=4)

## 4. Key Results and Benchmarks

- **Wins all 15 backbone-benchmark pairs over TTRL.** Qwen-2.5-Math-1.5B AIME 2024: 15.8 → 20.8 (+31.6% relative); Qwen-3-4B AIME: 36.4 → 40.0. Gains grow with difficulty (MATH-500 L5 +4.3% over TTRL vs L1 +0.2%). [pp. 6-7, Table 1](https://arxiv.org/pdf/2603.02203v2#page=6)
- **Not just distillation:** using the policy as its own verifier still beats TTRL on all three backbones tested (e.g. Math-1.5B 15.8 → 16.7). [p. 8, Table 2](https://arxiv.org/pdf/2603.02203v2#page=8)
- **Soft weighting beats hard filtering:** the verifier is only ~73-75% accurate with 25-39% precision, so hard filtering propagates errors; ω = 5 is best and ω = 2 is within 0.4 points. [p. 8, Table 3, Fig. 7](https://arxiv.org/pdf/2603.02203v2#page=8)
- **Cheaper than more rollouts:** T3RL with 16 rollouts beats TTRL with 64 (AIME 20.0 vs 15.8) with about 60% fewer tokens and 63% fewer TFLOPs. [p. 9, Table 4](https://arxiv.org/pdf/2603.02203v2#page=9)
- **Tool in the verifier, not the policy:** giving the policy tool calls during rollouts (TTRL-Agent) degrades results. [p. 9](https://arxiv.org/pdf/2603.02203v2#page=9)
- **Non-math check:** Knights-and-Knaves puzzles with SMT-LIB2/Z3: 52.13 → 78.50, while TTRL drops to 48.58. [p. 10, Table 6](https://arxiv.org/pdf/2603.02203v2#page=10)

## 5. Limitations and Future Work

A 0.5B verifier makes things worse than TTRL (average −1.4 points; AIME −100% relative from a 0.4 base) through hardcoded prints and broken code. Gains are small on easy tasks. Only math and one logic domain, 1B-4B policies. [pp. 10, 15, Table 8](https://arxiv.org/pdf/2603.02203v2#page=10)

## 6. Related Work

Builds on TTRL (Zuo et al. 2025, arXiv:2504.16084) and verifier-based test-time scaling (T1, PRMs, best-of-N).

**Synthesis links:** [[evaluating-self-improvement]] — a measured case where an unverified self-generated reward reinforces errors, and a minimum verifier capacity below which verification adds noise; [[self-improving-llm-agents]] — weight-level self-improvement at test time. **Supersede check:** supersedes nothing admitted.

## 7. Glossary

- **TTRL:** test-time RL with majority-vote pseudo-labels.
- **False-popular mode collapse:** RL on a wrong majority label that grows its own vote share.
- **ω (verification weight):** vote multiplier for rollouts the tool check accepts.
