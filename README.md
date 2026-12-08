# ReflectiveLoop

A literature-review knowledge base for self-improving agent harnesses, skills, and systems, following the LLM Wiki pattern. This branch contains **22 PDF-grounded papers**, with source notes, synthesis pages, and research questions.

Start with the [generated catalog](index.md), [overview](wiki/overviews/self-improving-llm-agents.md), [mechanism comparison](wiki/concepts/procedural-self-improvement.md), and [evaluation boundaries](wiki/concepts/evaluating-self-improvement.md).

## Search with qmd

The repo ships a project-local [qmd](https://github.com/tobi/qmd) config (`.qmd/index.yml`) for keyword, vector and hybrid search over `wiki/` and `sources/`. Review drafts in `agenda/llm-wiki-ops/pending-ingestions/` are indexed as a separate `pending` collection that ordinary searches skip.

```
npm install -g @tobilu/qmd      # or: bun install -g @tobilu/qmd
scripts/qmd_index.sh            # refresh index.md, then qmd update + qmd embed
qmd search "skill library"      # keyword (BM25)
qmd query "does harness evolution transfer across models?"   # hybrid + rerank
qmd search "verifier" -c pending                            # not-admitted drafts only
```

The first `qmd embed` downloads a ~330 MB embedding model; `qmd query` also fetches a reranker and a query-expansion model. The index database stays local and is git-ignored. `.mcp.json` registers `qmd mcp` so Claude Code in this folder gets qmd's `query`, `get`, `multi_get`, `status` and `metadata` tools. Rerun `scripts/qmd_index.sh` after each ingest.

## Added September 21, 2026

- [Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails](wiki/self-improving-agents/yu-2026-co-evolving-harnesses-and-models.md) — Expert-trajectory imitation can disrupt a student-specific evolved harness; localized corrections at student-visited states largely preserve its gains. The seven-task result strengthens compatibility testing, not a claim of demonstrated long-run recursive improvement.

## Added September 16, 2026

- [Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science](wiki/self-improving-agents/lin-2026-stellar-colosseum-a-many-agent.md) ([arXiv:2609.15983v2](https://arxiv.org/abs/2609.15983v2)) — Readiness-gated proof planning, overlapping candidate-and-critique aggregation, and localized repair with persistent research memory. An inference-time harness comparator; learning the controller or model remains future work.

## September 12 user-requested additions

- [Auto-RecSys](wiki/self-improving-agents/li-2026-auto-recsys-harnessing-autonomous-research.md) — Persistent industrial research agents with evolving playbooks; operational adaptation evidence and explicit limits on validation and transfer.
- [Ecdysis](wiki/self-improving-agents/yue-2026-ecdysis-efficient-and-effective-training.md) — Cross-task failure aggregation and diagnostic refinement before harness edits; frozen model-transfer tests and qualified accuracy/cost claims.

Originally published in [PR #6](https://github.com/DrSquare/ReflectiveLoop/pull/6), stacked on [PR #5](https://github.com/DrSquare/ReflectiveLoop/pull/5); both additions are now integrated into main through [PR #9](https://github.com/DrSquare/ReflectiveLoop/pull/9). See the [September 12 review log](logs/2026-09-12-codex-workspace.md) and [September 13 publication log](logs/2026-09-13-codex-workspace.md).

## September 11 scan additions and upgrades

- [Experience Funnel](wiki/self-improving-agents/gao-2026-experience-funnel-a-state-policy.md) (September 8) - Alternating state evolution and policy consolidation; a direct comparator for the research question, with reporting caveats.
- [HarnessCompass](wiki/self-improving-agents/zhang-2026-harnesscompass-guiding-automatic-harness-evolution.md) - Constrained harness search with independent task holdout and frozen-harness cross-model tests.
- [AutoHarness](wiki/self-improving-agents/lou-2026-autoharness-improving-llm-agents-by.md) - Generated action verifiers or complete code policies; environment-specific rather than learned editor transfer.
- [AutoSaddler](wiki/self-improving-agents/park-2026-autosaddler-automatic-harness-optimization-with.md) - Exact-PDF upgrade of the entry on main, correcting offline-learning interpretation and narrative arithmetic.

## Earlier September 11, 2026 UTC additions

- [SkillAdam](wiki/self-improving-agents/li-2026-skilladam-stable-and-efficient-skill.md) — SkillAdam uses persistent issue history and an adaptive edit budget to stabilize optimization of natural-language skill documents around frozen models.
- [SE-GoS](wiki/self-improving-agents/fu-2026-se-gos-self-evolving-graph.md) — SE-GoS evolves the graph and descriptions used to retrieve existing skills, while preserving skill content, model weights, and the retrieval algorithm.
- [SkillForge](wiki/self-improving-agents/yang-2026-skillforge-evolving-verifiable-skills-for.md) — SkillForge makes skill invocation explicit in agent trajectories and revises skills using usage outcomes while training the policy with GRPO.
- [Prime Agent](wiki/self-improving-agents/karten-2026-prime-agent-a-self-improving.md) — Prime Agent packages a persistent REPL, recursive agent sessions, and versioned harness state into a runtime for long-horizon reasoning and execution.
- [Evo-Harness](wiki/self-improving-agents/wei-2026-evo-harness-context-to-harness.md) — Evo-Harness compiles failed one-shot task executions into reusable general and task-type guidance for a frozen solver operating on a task stream.
- [SESA](wiki/self-improving-agents/fu-2026-self-play-meets-skill-evolution.md) — SESA couples search self-play to an evolving skill bank, allowing skill-conditioned learning to improve both model parameters and optional inference-time memory.
- [Self-Harness](wiki/self-improving-agents/zhang-2026-self-harness-harnesses-that-improve.md) — Self-Harness uses the same frozen model to solve tasks and propose bounded changes to its own harness, with regression scores deciding which edits survive.
- [Life-Harness](wiki/self-improving-agents/xu-2026-adapting-the-interface-not-the.md) — Life-Harness turns training-trajectory failures into reusable runtime interventions and freezes the resulting harness for held-out evaluation across model backbones.
- [MCE](wiki/self-improving-agents/ye-2026-meta-context-engineering-via-agentic.md) — MCE evolves the instructions and code that build context, then executes those skills to produce context artifacts, while keeping model weights frozen.
- [Darwin Godel Machine](wiki/self-improving-agents/zhang-2025-darwin-godel-machine-open-ended.md) — The Darwin Godel Machine evolves a population of coding agents that modify their own implementations, retaining useful stepping stones under empirical evaluation.

The four original papers are Meta-Harness, Hyperagents, SIA, and CoSkill. Their PDF-grounded corrections from PR #2 are now integrated into main. PR #4 merged into the PR #2 branch; AutoSaddler's initial entry merged through PR #3 and its full-text corrections are preserved under the same stem. Live state checked September 21: PRs #2 and #5 are closed and merged; the new scan starts from main without importing pending branches. EnvHarness and Dream-RSI remain unadmitted PDF-publication checkpoints despite PRs #10/#11 having merged; Procedural Graphs remains pending in draft PR #12.

## Daily scan

A ChatGPT task is configured for **08:00 America/Los_Angeles every day**, including daylight-saving changes. It searches primary sources, checks duplicates across the catalog and open PRs, adds exact PDFs and substantive notes, updates synthesis, validates the wiki, and publishes an ingestion PR. Following the user's September 13 instruction, it automatically merges eligible scan PRs into the default branch after validation, required checks/reviews, and mergeability checks pass. Conflicts, unresolved findings, missing PDFs, and unmerged dependencies block merging; existing draft/stacked PRs #2 and #5 remain untouched. The existing task was re-enabled, with the next scheduled date September 14. See the [scan procedure](agenda/llm-wiki-ops/daily-paper-scan.md) and [scan state](agenda/llm-wiki-ops/scan_state.json). No API key or GitHub Actions runner is required by this repository configuration; the scheduled task uses the connected research and GitHub tools.

## Add or validate papers

Follow [AGENTS.md](AGENTS.md), then run:

```bash
python3 scripts/build_index.py --apply
python3 scripts/validate_wiki.py
```

The [PDF manifest](papers/manifest.json) records versions and provenance. The [scan report](logs/reports/2026-09-11-literature-scan.md) records coverage, evidence qualifications, and pending work. All wiki content is English.
