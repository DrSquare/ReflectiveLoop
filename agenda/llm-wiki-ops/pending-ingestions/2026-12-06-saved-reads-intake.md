# Saved-reads intake — 2026-12-06

Owner request (December 6, 2026): use this repository to track self-improving-agent papers and research. This note records what came from the owner's recent saves, what was drafted, and what is still blocked. Nothing here is admitted to `wiki/`.

## Drafted, waiting on the exact PDF

| Paper | Pin | Draft | Why it belongs |
|---|---|---|---|
| ParetoRSI-Gym: Can AI Agents Improve Language Models Across Multiple Domains? | [2610.34386v1](https://arxiv.org/abs/2610.34386v1) | [source draft](wang-2026-paretorsi-gym-can-ai-agents.source.md) | Agent-driven data curation and fine-tuning over five rounds; +2.3 points at best, 24 of 45 cells regress after the proxy-best round. |
| Language Models Learn to Improve Language Models (LM2LM) | [2610.23344v2](https://arxiv.org/abs/2610.23344v2) | [source draft](lin-2026-language-models-learn-to-improve.source.md) | RL on research proposals with a calibrated surrogate reward; static surrogate ranking accuracy falls 0.72 → 0.37. |
| Tool Verification for Test-Time Reinforcement Learning (T3RL) | [2603.02203v2](https://arxiv.org/abs/2603.02203v2) | [source draft](liao-2026-tool-verification-for-test-time.source.md) | Tool-verified voting stops majority-vote test-time RL from reinforcing popular wrong answers; AIME 15.8 → 20.8 on Qwen-2.5-Math-1.5B. |

All three drafts were written from a text rendering of the pinned version because arxiv.org was refused by the drafting session's network policy. Admission needs: download the exact pinned PDF, record SHA-256/bytes/pages in `papers/manifest.json`, re-check every page citation, then move the draft to `sources/` and `wiki/self-improving-agents/` with the reciprocal synthesis links each draft proposes.

## Non-paper resources (not wiki candidates)

- OpenAI cookbook walkthrough on improving an agent from traces and evals (dataroom task, Promptfoo, HALO, Codex handoff). Practice guide; no measured gain reported.
- "Building always-on agents" talk (Anthropic, November 13, 2026). Practice talk.

## Out of scope

- Organizing Intelligence (Imas, Koh, Legg; arXiv:2611.05417v1, econ.TH). Economics of AI in firms, not self-improvement methods. Not queued.

## Unopened saves to trace to papers

Saved posts whose underlying papers were not identified: Auto Recommender Harness; Agent and Multi-turn RL; NVIDIA new RL method; LLM RL score centering; weight rewriting in LLMs; Evolving Infra; "Agent from traces" short video. Each needs its primary paper found before it can enter the backlog.
