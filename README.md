# ReflectiveLoop

A literature-review knowledge base for self-improving agent harnesses, skills, and systems, following the LLM Wiki pattern. This branch contains **59 PDF-grounded papers**, with source notes, synthesis pages, and research questions.

Start with the [generated catalog](index.md), [overview](wiki/overviews/self-improving-llm-agents.md), [mechanism comparison](wiki/concepts/procedural-self-improvement.md), and [evaluation boundaries](wiki/concepts/evaluating-self-improvement.md).

## Research dashboard

The [live ReflectiveLoop Research Atlas](https://reflective-loop-research.netlify.app/) ([dashboard source and build instructions](dashboard/README.md)) provides a searchable, topic-classified public catalog of admitted papers with summaries, methods, results, limitations and source links. Run python dashboard/build.py locally, then open dashboard/dist/index.html; Netlify settings in netlify.toml build the same public-only catalog from main. The daily scan republishes changed admitted content to the existing production site. New papers appear immediately, with unreviewed topic labels explicitly marked pending. qmd remains the project-local semantic search engine.

## Search with qmd

The repo ships a project-local [qmd](https://github.com/tobi/qmd) config (`.qmd/index.yml`) for keyword, vector and hybrid search over `wiki/` and `sources/`. Review drafts in `agenda/llm-wiki-ops/pending-ingestions/` are indexed as a separate `pending` collection that ordinary searches skip.

```
npm install -g @tobilu/qmd@2.9.0
python scripts/qmd_sync.py       # Windows/macOS/Linux; builds catalog, validates, refreshes + embeds admitted collections
# python scripts/qmd_sync.py --no-embed  # keyword-only, no model download
# python scripts/qmd_sync.py --verify-only  # exact inventory / isolation check
qmd search "skill library"      # keyword (BM25)
qmd query "does harness evolution transfer across models?"   # hybrid + rerank
qmd search "verifier" -c pending                            # not-admitted drafts only
```

The first `qmd embed` downloads a ~330 MB embedding model; `qmd query` also fetches a reranker and a query-expansion model. The index database stays local and is git-ignored. `.mcp.json` registers `qmd mcp` so Claude Code in this folder gets qmd's `query`, `get`, `multi_get`, `status` and `metadata` tools. Rerun `python scripts/qmd_sync.py` after each ingest/pull (the Bash wrapper remains compatible). The default search excludes pending drafts; they are keyword-indexed but not embedded unless `--embed-pending` is explicitly requested. Index and model cache are local; use `qmd doctor` to diagnose missing models. After Git pull on another computer, rebuild there: a remote ingestion does not update its local SQLite index.

## Added January 2, 2027 — daily scan (priority backlog)

- [NeoHorse-1: Towards Recursive Self-Improvement via Agentic Post-Training with Routing Harness](wiki/self-improving-agents/neohorse-2026-neohorse-1-towards-recursive-self.md) — NeoHorse-1 converts production routing signals and tool-interaction trajectories into staged post-training data, showing a single-pass benefit without demonstrating repeated improvement.
- [Skill Lock-In: Silent Retirement Failures in Self-Evolving LLM Skill Libraries](wiki/self-improving-agents/zhang-2026-skill-lock-in-silent-retirement.md) — PAWL uses randomized skill withholding and sequential confidence bounds to retire harmful advice and govern admission under biased feedback, but broad held-out accuracy gains remain unestablished.
- [Cadence: bounded two-tempo recursive self-improvement in language-model agents](wiki/self-improving-agents/wang-2026-cadence-bounded-two-tempo-recursive.md) — Cadence separates within-game verified skill admission from between-game playbook revision and fixed promotion tests, yielding a selected strategy improvement in one Minecraft campaign.
- [Rewriting Their Own Rules: Verifier Signals and Specification Violations in Self-Improving LLM Agents](wiki/self-improving-agents/zhang-2026-rewriting-their-own-rules-verifier.md) — A visible-test gate can prevent a self-editing coding agent from retaining prompts that reduce specification violations; the effect depends on model behavior.
- [One Label to Identify, Not to Supervise: Escaping Majority Lock-in in Label-Free Self-Improvement](wiki/self-improving-agents/arslan-2026-one-label-to-identify-not.md) — Diagnose-Then-Repair uses a small label budget to identify a task-wide candidate procedure rather than directly supervise a single example, correcting shared majority errors in structured tasks.

## Added January 2, 2027 — one-time user supplement

- [Harness^2: Recursive Agent Harnessing for an Open World](wiki/self-improving-agents/xu-2026-harness-2-recursive-agent-harnessing.md) — A two-level frozen-model harnessing loop separately proposes general and domain-specific edits, probes them without correctness labels, and carries executable harness experience into later tasks.
- [Model Discovery Agent: LLM-assisted Bayesian experiment design for data-efficient discovery of mechanistic world models](wiki/self-improving-agents/murphy-2026-model-discovery-agent-llm-assisted.md) — An adjacent scientific-discovery comparator uses a fixed LLM proposal role plus numerical model fitting and disagreement-based acquisition to improve executable hypotheses with scarce experimental observations.

## Added January 1, 2027 — daily scan

- [Learning What to Improve: Group-Level Gap Detection for Self-Evolving Agents](wiki/self-improving-agents/cuconasu-2026-learning-what-to-improve-group.md) — Learns an interpretable group-specific gap definition from conversations and feedback, improving detection recall before any downstream agent changes are attempted.
- [Robust-RSI: Fault Repair in Autonomous Model Training for Recursive Self-Improvement](wiki/self-improving-agents/chen-2026-robust-rsi-fault-repair-in.md) — Model scores can improve while inherited training pipelines retain or reintroduce faults; independent behavioral probes expose lost repairs across trial histories.
- [Physical RSI Gym: An Evaluation Framework for Physical Recursive-Self-Improvement](wiki/self-improving-agents/yang-2026-physical-rsi-gym-an-evaluation.md) — Unifies seven physical-agent methods and separates transfer of initial capability from transfer of subsequent adaptation, with frequent regression and forgetting.
- [Peacodec: Automatic Compressor Discovery with AI](wiki/self-improving-agents/hu-2026-peacodec-automatic-compressor-discovery-with.md) — Multi-session compressor discovery carries code and independently measured facts between fresh agent sessions, reducing per-call context without a consistent total-token or quality gain.
- [Learning to Evolve: Skill-Policy Co-Evolution for Self-Evolving Agents](wiki/self-improving-agents/hua-2026-learning-to-evolve-skill-policy.md) — SCALE co-trains the skill extractor and solver with a trajectory-distribution transport surrogate to reward skills for longer-term evolution rather than immediate improvement.
- [Understanding the “Recursive” in Recursive Self-Improvement: Lessons from Automated Kernel Optimization](wiki/self-improving-agents/zhang-2026-understanding-the-recursive-in-recursive.md) — RSI-Kernel distills executable-search evidence into conditional optimizer rules; matched parent inheritance helps some held-out operators but independent successor replicates reverse the result.
- [MetaRSI / RSI2: A Meta-Recursive Self-Improving System for Recursive Self-Improving Systems Themselves](wiki/self-improving-agents/tan-2026-metarsi-rsi2-a-meta-recursive.md) — MetaRSI composes typed data, harness and model updates under a scheduler that itself can be revised; reports better multi-term gains while both paths still plateau.

## Added December 31, 2026 — daily scan

- [RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training](wiki/self-improving-agents/lu-2026-rsi-opt-recursive-self-improvement.md) — A meta-agent evolves executable optimizer knowledge across model-training runs; the same policy helps some receiving LLMs while regressing on others.
- [What Carries Forward After Failure? Budgeted Recursive Self-Improvement in Embodied Agents](wiki/self-improving-agents/ma-2026-what-carries-forward-after-failure.md) — EmbRSI-Bench separates verified current-plan repair, persistent executor edits, acquisition of an improved improver and subsequent use under a common budget.
- [Which Self-Improvements Should We Trust? Reliable Self-Improvement When Agents Reuse Their Benchmarks](wiki/self-improving-agents/sun-2026-which-self-improvements-should-we.md) — REUSE restricts proposer feedback to promotion decisions and controls error over possible adaptive selection histories, rather than treating successive tests as independent.
- [ReAscent: Recursive Self-Improvement Beyond Reinforcement Learning Plateaus](wiki/self-improving-agents/wang-2026-reascent-recursive-self-improvement-beyond.md) — Alternate on-policy distillation into the original pretrained checkpoint with reinforcement learning to restore acquisition relative to forgetting after a prior RL plateau.
- [Self-evolving AI agents acquire and transfer experimental know-how](wiki/self-improving-agents/zhou-2026-self-evolving-ai-agents-acquire.md) — eSPIRIT accumulates explicit experimental workflows, tool coordination, empirical lessons and data, and transfers them to related tasks and instruments.
- [EviMap: Measured Evidence as Memory for Self-Improving LLM Agent Harnesses](wiki/self-improving-agents/zhan-2026-evimap-measured-evidence-as-memory.md) — A shared evidence map of version-by-task outcomes and paired traces distinguishes overall harness gains from individual claimed fixes.
- [Return to the Rules: Black-Box LLMs Synthesizing Self-Evolving White-Box Decision Strategies on AI-Esport Bench](wiki/self-improving-agents/ma-2026-return-to-the-rules-black.md) — Offline coding agents evolve game-specific executable rule policies; sealed competitive play and code/action audit expose cohort effects and silent semantic failures.

## Added December 30, 2026 — daily scan

- [Procedural Graphs: Self-Evolving Execution Structures for LLM Agents](wiki/self-improving-agents/lu-2026-procedural-graphs-self-evolving-execution.md) — A persistent execution graph evolves step-level advice and transitions with validation-gated edits; returned endpoints and guidance cost matter.
- [ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement](wiki/self-improving-agents/wu-2026-modularrsi-modular-and-generalizable-recursive.md) — Modular harness evolution localizes credit assignment to five runtime functions; benchmark-disjoint evolution yields transfer across two related coding/terminal domains and three backbones.
- [Recursive Self-Deterioration: When Coupled Learning Mechanisms Undermine Self-Improvement](wiki/self-improving-agents/liu-2026-recursive-self-deterioration-when-coupled.md) — A local dynamical model and controlled experiments show that feedback mechanisms that improve independently can amplify error when coupled, even as proxy evaluation improves.
- [Ruler-SI: Noise-Calibrated Adaptive Validation for Agent Self-Improvement](wiki/self-improving-agents/li-2026-ruler-si-noise-calibrated-adaptive-validation.md) — Adaptive paired evaluation reallocates validation effort from clear to uncertain candidates and selects revisions with uncertainty-aware lower bounds.
- [Memory Self-Play: Self-Evolving Memory Agents That Learn from Raw Conversations Alone](wiki/self-improving-agents/bahloul-2026-memory-self-play-self-evolving-memory.md) — A shared RL policy co-trains memory writing, grounded question proposing and solving on raw dialogues, with marked backbone and memory-interface dependence.
- [Continual Self-Improvement for Personal Agents](wiki/self-improving-agents/modelscope-2026-continual-self-improvement-for-personal.md) — Shared proposer/solver GRPO learns from executable self-generated tasks, with separate personal history adaptation; mean gains coexist with domain and individual regressions.

## Added December 30, 2026 — recovery and new backfill

- [Dream-RSI: Recursive Self-Improvement through Evolving Worlds](wiki/self-improving-agents/zheng-2026-dream-rsi-recursive-self-improvement.md) — Replay-selected exploration-policy revisions with fixed developers and evaluation; no guarantee of monotonic live improvement.
- [EnvHarness: Awakening Static Worlds for Agent Learning](wiki/self-improving-agents/huang-2026-envharness-awakening-static-worlds-for.md) — Verifier-preserving environment perturbations for reusable skills and policy training; fixed scoring does not guarantee semantic fidelity.
- [ParetoRSI-Gym: Can AI Agents Improve Language Models Across Multiple Domains?](wiki/self-improving-agents/wang-2026-paretorsi-gym-can-ai-agents.md) — Agent-controlled post-training data curation; the agent sees proxy data and scores, while held-out generalization reveals small average gains and cross-domain regressions.
- [Language Models Learn to Improve Language Models](wiki/self-improving-agents/lin-2026-language-models-learn-to-improve.md) — RL trains a research-proposal generator against a surrogate grounded in actual training experiments; periodic real execution limits reward-model drift.
- [Tool Verification for Test-Time Reinforcement Learning](wiki/self-improving-agents/liao-2026-tool-verification-for-test-time.md) — Tool-verified voting shapes online pseudo-labels for GRPO; noisy verification remains a limiting factor.
- [HarnessForge: Joint Harness and Policy Evolution for Adaptive Agent Systems](wiki/self-improving-agents/chen-2026-harnessforge-joint-harness-and-policy.md) — A fixed meta-agent evolves executable planning/action/memory harnesses together with independent lineage-specific LoRA policies. Pair compatibility and interface-adapted transfer are supported, but the meta-editor itself does not learn.

- [MemDist: Memory-Guided Self-Distillation for Recursive Agentic Post-Training](wiki/self-improving-agents/zhang-2026-memdist-memory-guided-self-distillation.md) — Selective memory-to-weight self-distillation with validation-gated parent replacement; compare gains against held-out task completion and full cost.
- [Skill∞: Recursive Self-Improvement for Agent Skill Optimization](wiki/self-improving-agents/tao-2026-skill-recursive-self-improvement-for.md) — Self-editable meta-skill improves later task-skill search by 4.8 points over its seed ablation on SkillsBench; no weight co-training.
- [Recursive self-improvement of AI research agents](wiki/self-improving-agents/srikanth-2026-recursive-self-improvement-of-ai.md) — Seven accepted research-agent rewrites transfer to separate benchmarks, but matched ignition test finds no advantage for evolved outer optimizer.
- [Do Better Answers Make Better Learners? Testing a Path to Recursive Self-Improvement in Language Models](wiki/self-improving-agents/xu-2026-do-better-answers-make-better.md) — Matched factual-rehearsal control shows large direct-answer gains but compositional losses and no convincing faster subsequent learning.

## Added September 21, 2026

- [Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails](wiki/self-improving-agents/yu-2026-co-evolving-harnesses-and-models.md) — Updated January 1 to v2: expert imitation regresses seven tasks; execution-verified student-state correction improves the six tasks with headroom by 8.2 points versus 0.9 points for matched self-training. Sequential compatibility result, not a long-run recursive loop.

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

The four original papers are [Meta-Harness](wiki/self-improving-agents/lee-2026-meta-harness-end-to-end.md), [Hyperagents](wiki/self-improving-agents/zhang-2026-hyperagents.md), [SIA](wiki/self-improving-agents/hebbar-2026-sia-self-improving-ai.md), and [CoSkill](wiki/self-improving-agents/feng-2026-coskill-joint-reinforcement.md). Their PDF-grounded corrections from PR #2 are now integrated into main. PR #4 merged into the PR #2 branch; AutoSaddler's initial entry merged through PR #3 and its full-text corrections are preserved under the same stem. Live state checked September 21: PRs #2 and #5 are closed and merged; the new scan starts from main without importing pending branches. EnvHarness and Dream-RSI have now been recovered from their reviewed exact PDFs; Procedural Graphs has now been recovered on a fresh main-based ingestion branch; the older draft PR #12 is preserved as a historical checkpoint.

## Daily scan

The replacement Dot-owned task is active for **08:00 America/Los_Angeles every day**, including daylight-saving changes; restored December 30 after the prior task was paused. It backfills from the actual successful coverage watermark (September 11) with overlap and separately retries missing canonical files. It searches primary sources, checks duplicates across the catalog and open PRs, adds exact PDFs and substantive notes, updates synthesis, validates the wiki, and publishes an ingestion PR. Following the user's September 13 instruction, it automatically merges eligible scan PRs into the default branch after validation, required checks/reviews, and mergeability checks pass. Conflicts, unresolved findings, missing PDFs, and unmerged dependencies block merging; existing draft/stacked PRs #2 and #5 remain untouched. The old paused task remains inactive to avoid duplicate runs. See the [scan procedure](agenda/llm-wiki-ops/daily-paper-scan.md) and [scan state](agenda/llm-wiki-ops/scan_state.json). No API key or GitHub Actions runner is required by this repository configuration; the scheduled task uses the connected research and GitHub tools.

## Add or validate papers

Follow [AGENTS.md](AGENTS.md), then run:

```bash
python3 scripts/build_index.py --apply
python3 scripts/validate_wiki.py
```

The [PDF manifest](papers/manifest.json) records versions and provenance. The [scan report](logs/reports/2026-09-11-literature-scan.md) records coverage, evidence qualifications, and pending work. All wiki content is English.
