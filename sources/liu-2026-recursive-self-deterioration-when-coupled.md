---
title: "Recursive Self-Deterioration: When Coupled Learning Mechanisms Undermine Self-Improvement"
authors: "Xinyi Liu; Yutong Hu; Yingchuan Zhang; Huimin Cheng; Haoran Lu; Tao Wang; Wenxuan Zhong; Ping Ma"
year: 2026
doi: "arXiv:2612.31822"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2026-12-30"
arxiv_version: "2612.31822v1"
pdf_pages: 58
pdf_sha256: "069815e37ae1640f48e02fef38dee461d75ab7caf12bb5ffbc17311917f187af"
---

## One-line Summary

A local dynamical model and controlled experiments show that feedback mechanisms that improve independently can amplify error when coupled, even as proxy evaluation improves.

## 1. Document Information

Exact [58-page pinned PDF](../papers/liu-2026-recursive-self-deterioration-when-coupled.pdf), 2612.31822v1; retrieved 2026-12-30, SHA-256 recorded in manifest. Layout extraction and cited result pages checked. No independent experiment reproduction. Paper-linked [implementation](https://github.com/mivolis/RSD), public link returned HTTP 200; code not audited.

## 2. Key Contributions

- Separates the inherited-error route, environment-selection route and their joint propagation paths. Under specified local linear and protected-objective assumptions, derives a stability boundary and shows why isolated ablations can miss coupled deterioration. [PDF pp. 4–9](https://arxiv.org/pdf/2612.31822v1#page=4)

## 3. Methodology and Architecture

Models learner deviation, a persistent defect and an endogenous environment as a coupled recurrence. With reinforcing routes, shared correction capacity means attenuation requires total feedback gain below one; coupling can move that boundary without changing single-route dynamics. A quadratic protected readout under a dominant-mode condition relates spectral amplification to protected loss, while a weakly sensitive reported metric may fail to detect it. Experiments pair random draws in linear simulations, use a logistic learner on noisy digit images with spurious feature, then intervene on teacher target versus admission routes in RoTTA. [PDF pp. 7–11](https://arxiv.org/pdf/2612.31822v1#page=7)

## 4. Key Results and Benchmarks

- Linear simulation: of 441 joint settings, 339 labeled settings outside ambiguity bands all matched predicted regime; sample A isolated growth estimates 0.92 each versus 1.07 combined. [PDF pp. 9–10](https://arxiv.org/pdf/2612.31822v1#page=9)
- Digit self-training: base full-loop response 0.989 ± 0.003 versus re-identified 0.990; stronger coupling at 0.8 and 1 yields 1.003 and 1.008, with protected decline but no significant single-arm decline. Reidentification occurred after measurement. [PDF p. 10](https://arxiv.org/pdf/2612.31822v1#page=10)
- RoTTA preregistered five-seed 20-visit factorial: error rises 55.0 points both routes, 34.2 targets only, 4.9 admission only, 5.2 neither; interaction +21.1 points (95% CI 15.7–26.3). This is aggravation of an already failing target route, not two independently stable mechanisms failing together. [PDF p. 11](https://arxiv.org/pdf/2612.31822v1#page=11)

## 5. Limitations and Future Work

Local linear/quadratic conditions and visibility are assumptions, not universal guarantees of global LLM behavior. Controlled experiments are simplified supervised/test-time image learning, not end-to-end LLM-agent RSI. Finite-window changes need not follow limiting dynamics. Factorial endpoint differences do not equal common-path effects. [PDF pp. 8–11](https://arxiv.org/pdf/2612.31822v1#page=8)

## 6. Related Work

[[concepts/evaluating-self-improvement]], [[overviews/self-improving-llm-agents]], [[self-improving-agents/chen-2026-harnessforge-joint-harness-and-policy]], [[self-improving-agents/wang-2026-paretorsi-gym-can-ai-agents]].

Narrowing claim: even if isolated skill, memory or weight updates look beneficial, joint effects need a factorial and protected independent readout; the demonstrated boundaries concern specified feedback dynamics rather than real LLM-agent generalization. [PDF pp. 7–11](https://arxiv.org/pdf/2612.31822v1#page=7)

## 7. Glossary

- Protected objective: outcome evaluated independently of reported feedback.
- Spectral amplification: local deviations grow under a recurrence.
