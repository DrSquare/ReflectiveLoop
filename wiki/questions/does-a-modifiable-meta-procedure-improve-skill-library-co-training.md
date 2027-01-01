---
title: "Does a modifiable meta-procedure improve skill-library co-training?"
category: questions
tags: [self-improving-agents, harness, skill-library]
---

## Question
Would combining Hyperagents' editable meta-agent
procedure with CoSkill's joint Meta-Skill-Agent/Reasoning-Agent RL
training outperform either approach alone?

## Sharper follow-up
Specifically: would an editable procedure for proposing, diagnosing, or
selecting CoSkill-style skill edits improve adaptation to an unseen
skill-library environment under a matched budget? Changing the RL
objective itself is a separate, stronger intervention, not something
required by Hyperagents' reported mechanism. Hold external scoring and
test selection fixed to isolate the benefit of the editable procedure.
This is a proposed experiment, not an established finding in this wiki.

## What the knowledge base holds
- [[overviews/self-improving-llm-agents]] — [[zhang-2026-hyperagents]]
  tests transfer from joint paper-review/robotics runs to math grading.
  During imp@50, the transferred meta-agent is fixed while it generates
  new task agents. Both task and meta implementations are transferred,
  and main parent-selection/evaluation rules remain fixed. This is not
  an all-pairs transfer experiment or a self-rewriting RL optimizer.
  [§§3, 5.2, pp. 5, 9-11](https://arxiv.org/pdf/2603.19461v1#page=9)
- [[feng-2026-coskill-joint-reinforcement]] jointly trains reasoning and
  editing roles in one shared actor. Its fixed protocol stages local
  edits, verifies them by task replay, and updates weights with GiGPO.
  Removing editor RL removes its objective, not all shared-weight
  adaptation. Separate ALFWorld/WebShop runs do not test editor transfer.
  [§§3-4 and Appendix G, pp. 3-9, 20](https://arxiv.org/pdf/2609.04865v1#page=3)
- Neither paper evaluates the other's setting, so there is no direct
  evidence in this wiki either way.

## September 21 compatibility control

[[self-improving-agents/yu-2026-co-evolving-harnesses-and-models]] narrows the assumption that harness and policy improvements compose: expert imitation hurts an evolved student harness, whereas localized student-state corrections largely preserve gains. Add a harness-by-update-method factorial control before attributing a joint-training gain to an editable meta-procedure. Hold task split, teacher budget and model-selection exposure fixed; report taskwise regressions and repeated-round retention. This proposed design follows the paper's interference evidence, not a direct test of Hyperagents plus CoSkill. Its fixed correction pipeline and sequential LoRA SFT leave the original question unanswered. [PDF §§3.3-4, pp. 4-7](https://arxiv.org/pdf/2609.09134v2#page=5)

## Tentative answer
Unknown — no paper in this wiki tests this combination directly. This is a
candidate direction to flag if/when a paper explicitly combining
self-editable meta-procedures with skill-library co-training is ingested.

The full text narrows the analogy without resolving the question.
Hyperagents provides evidence for transferred agent-generation ability,
but its 200-iteration compounding endpoint is not significantly better
than initialization without transfer. CoSkill provides within-environment
co-training ablations, not cross-domain evidence. A clean test would
separately transfer the editor/procedure while holding task initialization,
total training and verification budgets, and test exposure constant.
These controls are this wiki's inference from the reported limitations.
[Hyperagents, §§5.2-5.3, pp. 10-13](https://arxiv.org/pdf/2603.19461v1#page=10);
[CoSkill, Table 2/Appendix F, pp. 8, 20](https://arxiv.org/pdf/2609.04865v1#page=8)

## September 11, 2026 UTC evidence update

The answer to the exact joint-training question remains unknown, but the novelty boundary is narrower:

- [[self-improving-agents/ye-2026-meta-context-engineering-via-agentic]] already evolves a reusable context-building procedure with a base executor and fixed model weights. Any claim of first learning the procedure behind skill/context construction must account for it. [pp. 5-7](https://arxiv.org/pdf/2601.21557v2#page=5)
- [[self-improving-agents/yang-2026-skillforge-evolving-verifiable-skills-for]] makes invocation observable and maintains skills using outcomes, but its teacher/editor is fixed. This does not establish the proposed jointly learned meta-procedure. [SkillForge, pp. 4-6](https://arxiv.org/pdf/2608.24747v1#page=4)
- [[self-improving-agents/fu-2026-self-play-meets-skill-evolution]] adds an especially useful evaluation control: the same learned solver with memory disabled versus enabled. This separates deployment retrieval from gains carried in weights, although it does not alone isolate all training mechanisms. [p. 6](https://arxiv.org/pdf/2607.29468v1#page=6)
- [[self-improving-agents/li-2026-skilladam-stable-and-efficient-skill]] offers a strong fixed stateful editor, and [[self-improving-agents/fu-2026-se-gos-self-evolving-graph]] offers a retrieval-only adaptation control. Both are relevant alternatives to changing the learned editing policy. [SkillAdam, pp. 6-7](https://arxiv.org/pdf/2609.08944v1#page=6); [SE-GoS, pp. 5-7](https://arxiv.org/pdf/2609.08228v1#page=5)

A sharper proposed experiment compares a fixed learned procedure, a fixed stateful editor, an evolving procedure, and CoSkill-style joint training under matched total budgets. Transfer the editor separately from the skill bank and solver weights into a disjoint environment. Keep final task scores out of edit selection, measure negative transfer and repeated-update degradation, and include memory-off evaluation. These are research-design inferences from [[concepts/procedural-self-improvement]] and [[concepts/evaluating-self-improvement]], not claims that the combination is novel across all unreviewed literature.

## September 11 scan: consolidation baseline and stronger transfer controls

[[self-improving-agents/gao-2026-experience-funnel-a-state-policy]] is close prior art: it alternates validated textual-state evolution with policy consolidation on SearchQA, ALFWorld, and WebShop. Alternation, state-policy compatibility, and memory-free deployment can no longer serve as the proposed contribution by themselves. It does not establish a learned, self-editable editor or transfer of that editor into a disjoint environment. Reporting inconsistencies prevent treating its small gains as decisive quantitative evidence. [PDF pp. 3-7](https://arxiv.org/pdf/2609.08919v1#page=3)

Add a fixed-editor alternating-distillation baseline, with both ordinary updated-state-success filtering and transition-aware weighting under the same rollout budget. Evaluate the full state, residual state, and no state with identical final policy weights. Cross transfer of the editor, bank, and policy independently; report adaptation curves on genuinely unseen environments, not merely independent training in several domains. This is a proposed design inference, not an established theorem or novelty guarantee.

Use [[self-improving-agents/zhang-2026-harnesscompass-guiding-automatic-harness-evolution]] as a constrained frozen-model harness baseline and [[self-improving-agents/park-2026-autosaddler-automatic-harness-optimization-with]] as a history-aware development-selection baseline. Their task/model holdouts strengthen the required evaluation standard but do not answer the learned-editor transfer question. [HarnessCompass pp. 5-6](https://arxiv.org/pdf/2608.01918v1#page=5); [AutoSaddler pp. 7, 20](https://arxiv.org/pdf/2608.23041v1#page=20)

## December 30 recovery

Dream-RSI and HarnessForge respectively add a replay-selected controller and joint harness/policy adaptation with fixed editors; EnvHarness changes training experience while preserving verification. [[self-improving-agents/lin-2026-language-models-learn-to-improve]] trains an improvement-proposal model using calibrated surrogate feedback; [[self-improving-agents/wang-2026-paretorsi-gym-can-ai-agents]] finds cross-domain tradeoffs in agent-curated post-training. [[self-improving-agents/liao-2026-tool-verification-for-test-time]] separates feedback verification from policy training. These narrow claims that improvements compose monotonically, but none establishes joint learned meta-procedure/skill-editor optimization against matched non-recursive baselines.

[[self-improving-agents/tao-2026-skill-recursive-self-improvement-for]] is a direct self-editable meta-skill comparator: 60.7% vs 55.9% without refining the meta-skill. [PDF p. 7](https://arxiv.org/pdf/2610.35434v1#page=7) It narrows any claim that the ability to change the skill editor alone is new; a learned joint policy/meta-skill optimization with held-out second-order transfer remains the distinct question.

[[self-improving-agents/srikanth-2026-recursive-self-improvement-of-ai]] supplies a matched ignition test: evolved outer optimizer does not exceed the human-engineered one (0.780 vs 0.782 on private grade across three runs per arm). [PDF p. 11](https://arxiv.org/pdf/2609.26457v1#page=11) Use common initial inner agents and independent external evaluation to distinguish better task execution from better improvement.

## January 1 evidence update

The exact combination remains untested, but novelty now requires stronger controls. [[self-improving-agents/hua-2026-learning-to-evolve-skill-policy]] co-trains extraction and policy using a learned long-horizon trajectory-distribution surrogate; compare this against direct skill reward, fixed editor, and memory-off evaluation. [[self-improving-agents/tan-2026-metarsi-rsi2-a-meta-recursive]] explicitly revises operator policies and the scheduler of data/harness/model updates; it reports a same-target term-two advantage (7.2 vs 4.9 points) but both five-term curves decay, not an independent disjoint-domain learned-editor transfer. [[self-improving-agents/zhang-2026-understanding-the-recursive-in-recursive]] tests parent-inherited vs root-rewritten policy under common feedback and budget; two favorable held-out cells reverse on another construction replicate. [SCALE pp. 5–8](https://arxiv.org/pdf/2612.32082v1#page=5); [MetaRSI pp. 24–25](https://arxiv.org/pdf/2609.06396v2#page=24); [RSI-Kernel p. 12](https://arxiv.org/pdf/2612.33075v1#page=12).

Require multiple independent outer optimizers, common inner starting state, equal total acquisition/deployment cost, disjoint receiving task/domain and separate source retention. [[self-improving-agents/yang-2026-physical-rsi-gym-an-evaluation]] demonstrates initial capability transfer and later gain can diverge; normalize for ceiling and retain absolute differences. [[self-improving-agents/chen-2026-robust-rsi-fault-repair-in]] shows why preserved semantic checks must be measured separately from model performance. The v2 harness/model correction study adds execution-verified local edits and a matched self-training arm, so neither simple co-training nor an editable scheduler alone is a defensible novelty claim. This is a proposed factorial research design, not a novelty guarantee.
