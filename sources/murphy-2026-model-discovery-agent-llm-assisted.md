---
title: "Model Discovery Agent: LLM-assisted Bayesian experiment design for data-efficient discovery of mechanistic world models"
authors: "Kevin Murphy"
year: 2026
doi: "arXiv:2608.09696"
category: "self-improving-agents"
source_format: "pdf"
text_extractor: "pdftotext-layout"
text_extracted_date: "2027-01-02"
arxiv_version: "2608.09696v5"
pdf_pages: 79
pdf_sha256: "345dac012770636c49d0218ec8c5f34b9df370f897396d389465b2bd64dfba79"
---

## One-line Summary

An adjacent scientific-discovery comparator uses a fixed LLM proposal role plus numerical model fitting and disagreement-based acquisition to improve executable hypotheses with scarce experimental observations.

## 1. Document Information

Exact [79-page pinned PDF](../papers/murphy-2026-model-discovery-agent-llm-assisted.pdf), 2608.09696v5, retrieved 2027-01-02; SHA-256 in manifest. All pages have text; key result pages checked visually. No benchmark reproduced. Paper-linked [GlucoseBench](https://github.com/murphyk/glucosebench) and [NeuronBench](https://github.com/murphyk/neuronbench); benchmark links; GlucoseBench returned HTTP 404 and NeuronBench HTTP 200 on retrieval date; code not audited.

## 2. Key Contributions

Separates LLM structural proposals from likelihood-based scoring, model-disagreement acquisition and held-out prediction. The hypothesis set can expand when fit is poor (M-open), mutate executable candidate laws and prune by evidence/fit; no self-editing of the experiment-design or inference procedure is demonstrated. [PDF pp. 2–5, 19–21](https://arxiv.org/pdf/2608.09696v5#page=2).

## 3. Methodology and Architecture

At each turn choose an intervention/initial condition/input policy under a finite experiment budget; append the observed trajectory; infer a distribution over candidate mechanism structures and parameters, integrating latent state where needed. Residual diagnostics trigger LLM proposals for new structures. Estimate model evidence using SMC or BIC, rank/prune candidate pool, choose next action via predictive disagreement (an approximation to information gain, not exact EIG), forecast held-out queries by model averaging or MAP prediction. Chemistry uses bounded least squares/BIC and continuous CMA-ES; GlucoseBench uses reduced ODEs, EKF and discrete acquisition; NeuronBench uses stochastic or deterministic dynamics with particle-filter/SMC or plug-in inference. Main final total budgets are 25, 6 and 10 observations/trajectories respectively. [PDF pp. 2–8, 36–44, 55–57](https://arxiv.org/pdf/2608.09696v5#page=4).

## 4. Key Results and Benchmarks

- ChemBench, 57 worlds × 3 seeds: at 25 observations MDA passes 78.4% versus 15.8% for the adapted common-validation LLM-AutoSciLab baseline (all 171 cells, invalid laws fail); among 115 paired evaluable cells over 54 worlds, normalized squared log-error ratio is 0.00351 (95% CI 0.00152–0.00830). At 15 observations hybrid initialization plus subsequent LLM expansion versus nine fixed seed laws improves pass rate by 33.3 points (95% CI 22.8–43.9); out-of-library worlds +39.6 points. This ablation does not isolate later expansion alone. [PDF pp. 37–38](https://arxiv.org/pdf/2608.09696v5#page=37).
- GlucoseBench uses 30 simulated patients, 2 seed +4 selected episodes and 12 novel intervention queries per patient, with 45-minute input prefix for main CGM forecasts. MDA predicts glucose more accurately than ICL, ARX and SINDYc; simpler methods compete on insulin. Prefix comparison uses common valid 273/360 patient-query pairs, one algorithmic replicate per patient; not clinical validation. [PDF pp. 6–8, 44](https://arxiv.org/pdf/2608.09696v5#page=44).
- NeuronBench controlled replay shares six worlds × three seeds, frozen initial archives and data from the SDE–SMC parent; stochastic PF/optimization+BIC and BSL/BIC give geometric learning-curve error ratios 0.894 and 0.897 relative to stochastic SMC, whereas deterministic ODE/BIC gives 2.974. The 0.38 vs 7.41 six-feature nMSE in Fig. 4b is for 24 queries in the illustrated world after ten trajectories, not the aggregate of all worlds. [PDF pp. 8–9, 56–57](https://arxiv.org/pdf/2608.09696v5#page=57).
- Seven auxiliary BoxingGym domains are included; active versus random designs show no advantage on the reported location task. [PDF pp. 59–65](https://arxiv.org/pdf/2608.09696v5#page=65).

## 5. Limitations and Future Work

Forecast accuracy under finite held-out interventions does not establish unique mechanism recovery or causal identification. Acquisition uses a domain-specific surrogate and differing numerical backends; LLM-based and numerical comparators are experiment-budget matched, not compute matched. Chemistry comparison uses an adapted baseline and a selected valid subset for loss; retain all-cell pass rate separately. Glucose and neuron studies are simulated; one replicate per virtual patient or fixed replay histories do not establish robustness over independently evolved scientific agents. Pruning can discard useful later laws; reusable mechanism discovery and more efficient inference are future directions. No improvement of the LLM proposer itself, weight update, or demonstrated transfer of an improved improver. [PDF pp. 2, 5, 8–9, 37–38, 44, 57, 65](https://arxiv.org/pdf/2608.09696v5#page=8).

## 6. Related Work

[[overviews/self-improving-llm-agents]], [[concepts/evaluating-self-improvement]], [[self-improving-agents/zhou-2026-self-evolving-ai-agents-acquire]], [[self-improving-agents/srikanth-2026-recursive-self-improvement-of-ai]].

A useful user-selected comparator for scientific RSI: an unchanged outer experiment procedure can discover much better domain-specific mechanistic artifacts. The result motivates independent evidence and active tests of hypotheses, but should not be counted as a demonstrated recursively improving agent. Compare an evolving proposal policy against the same fixed numerical inference and acquisition process on new worlds under a matched experiment and compute budget.

## 7. Glossary

- M-open: true mechanism may be outside the finite current library.
- SMC: sequential Monte Carlo over parameters; particle filtering can separately integrate stochastic states.
- BIC: Bayesian information criterion approximation to model evidence.
- VoI: value of information; disagreement is used as an acquisition surrogate.
