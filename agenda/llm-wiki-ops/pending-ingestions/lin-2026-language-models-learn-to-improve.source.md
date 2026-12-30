# LM2LM — source review draft

**Historical intake draft (superseded by the December 30 reviewed source; see root catalog):** built from a text rendering of the pinned version (alphaXiv full-text service), not from the exact PDF. The exact PDF could not be downloaded in the drafting session (arxiv.org refused by the session's network policy), so no SHA-256, byte count or Git blob is recorded. This draft cannot become a `sources/` or `wiki/` page until the exact PDF is retrieved and the citations are re-checked. Page numbers follow the rendering and are unverified.

## One-line Summary

RL-trains a 27B open model to propose language-model training changes, using a frozen LLM "research world model" (RWM) that predicts each proposal's gain from real experiment records as the reward, and periodically executes top-rated proposals to recalibrate that reward.

## 1. Document Information

- **Identity:** Minhua Lin, Zijun Wang, Zewen Liu, Zhaotian Weng, Bing He, Zhan Shi, Benoit Dumoulin, Xiang Zhang, Suhang Wang, Hanqing Lu; Penn State, UC Santa Cruz, Emory, UC Santa Barbara, Amazon. arXiv:2610.23344v2 [cs.CL], November 2, 2026. [p. 1](https://arxiv.org/abs/2610.23344v2)
- **Artifact:** exact PDF not retrieved; pin `2610.23344v2`.
- **Reading scope:** abstract, §4 experiments (Table 1, Figs. 3 and 5), Appendices D.2, F, G and H/I case studies.

## 2. Key Contributions

- Replaces real execution as the RL reward with an **in-context surrogate**: a frozen LLM reads real experiment records and predicts the gain of a new proposal. This is what makes RL over research proposals affordable. [p. 1]
- **On-policy calibration:** after steps 16, 40 and 64, the proposals the RWM rates highest are actually run and their outcomes added to its records. [p. 7]
- Shows, with a static-RWM control, how a surrogate reward decays as the policy shifts. [p. 9]

## 3. Methodology and Architecture

Eight environments: four autoregressive families (OLMo-3, Qwen3, NanoChat, Marin) and four diffusion families. 40 training and 10 held-out tasks; 300 curated records, 100 of which seed the RWM. Qwen3.8-27B proposer, GPT-6-sol as RWM, DAPO for 96 steps; rewards clipped. Evaluation runs four proposals per held-out state for real and reports Avg@4, Best@4 and negative-gain rate in 10⁻³ bits per byte (AR) or 10⁻² nats (diffusion). [pp. 6-7]

## 4. Key Results and Benchmarks

- **AR held-out states:** Avg@4 17.06 for LM2LM vs 6.15 for GPT-6-sol with 300 real records in context, and −7.94 for the untrained base. Diffusion: 7.10 vs 4.94. [p. 6, Table 1]
- **Fine-tuning on past records fails:** SFT −12.19 and rejection-sampling FT −22.95 Avg@4 on AR. [p. 6]
- **Still many bad proposals:** 39.2% of LM2LM AR proposals have negative real gain, higher than GPT-6-sol-ICL's 29.6%. [p. 7]
- **Cost:** 200 real runs, $40.1k data-generation cost vs $60.0k for 300-record ICL (about 33% lower); $56.1k vs $60.0k once RL training GPU cost is added. [pp. 7, 23]
- **Surrogate drift without calibration:** the static RWM's pairwise ranking accuracy falls 0.72 → 0.37 (below chance) and its advantage cosine 0.69 → −0.42 by step 128; LM2LM holds 0.61. [p. 9]
- **Concrete failure:** the initial RWM rated a NanoChat optimizer change at +0.7 to +1.25 against a real −1.46; the static variant raised that change's share of NanoChat proposals from 30% to 79%. [p. 9]
- **Gains are uneven:** the AR advantage is largest on Qwen3; on NanoChat no method clears about 2σ of seed noise. [p. 22]

## 5. Limitations and Future Work

Gains are reported against seed noise and vary by family; calibration choice matters (random calibration admitted a misleading OLMo record that cut OLMo Avg@4 from 7.39 to −6.37). The RWM is a proprietary model; costs depend on stated GPU and token prices. [pp. 22-24]

## 6. Related Work

Connects to research-agent and AutoResearch work and to reward overoptimization (Gao et al. 2023). Cites the authors' own "Harness updating is not harness benefit" (arXiv:2605.30621), a backlog candidate for this wiki.

**Proposed synthesis links (on admission):** [[evaluating-self-improvement]] — the static-RWM collapse is direct evidence that surrogate feedback must be re-grounded in real outcomes; [[self-improving-llm-agents]] — model-level counterpart to harness loops. **Supersede check:** supersedes nothing; it adds a measured case of surrogate reward decay.

## 7. Glossary

- **RWM (research world model):** frozen LLM that predicts a proposal's gain from in-context experiment records.
- **On-policy calibration:** executing current top-rated proposals and adding their real outcomes to the RWM records.
