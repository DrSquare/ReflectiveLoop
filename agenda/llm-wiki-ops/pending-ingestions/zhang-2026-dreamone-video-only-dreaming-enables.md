# Pending exact-PDF review — DreamOne
Not admitted; no source/wiki/dashboard entry. Pinned [PDF](https://arxiv.org/pdf/2612.51192v1), 22 pages, 19008196 bytes, SHA-256 `512f6d1de909864dc4feec00990fd94751e131402f6d1cd14c07920da759378a`. Retrieved and extracted with pdftotext -layout January 1, 2027, PyMuPDF opened without repair; visual review pp. 5–6. Exact unmodified bytes are too large for the 16 MiB connector request limit (base64 25344264 bytes). Project page https://projects.thelabone.org/dreamone/ HTTP 200; implementation not audited.

## Review evidence
Junyu Zhang, Mingtong Zhang, Runpei Dong, Xialin He, Edison Zhu, Yuchen Zhou, Saurabh Gupta, C. Karen Liu, Dhruv Shah, Huan Zhang, Jiayuan Mao. DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models.

The unified model expands unseen-task instructions, dreams candidate video trajectories and grades their imagined task completion. Fine-tune the unified video/action model on selected imagined videos (video loss only) mixed with original demonstrations to retain actions for seen tasks. No new action-label or physical rollouts in the test-time update. VPP2* is a paired WAM plus external Qwen3-VL-235B, not a single unified self-grader. [PDF pp. 3–5](https://arxiv.org/pdf/2612.51192v1#page=3).

Table 1 LIBERO OOD success Cosmos3-Nano 5.0→25.1→38.3% across two iterations, average ID 94.7→95.6→94.5%; VPP2* OOD 64.1→89.4% after one, ID 98.5→98.4. Table 2 random video selection yields 10.9% OOD, self reward 25.1%, human judgment 34.5%, actual expert rollout videos 51.1%; video quality and reward accuracy remain constraints. Fig. 3 real Franka: 11 unseen tasks, 10 trials each, Cosmos3 29.1→69.1%; five seen tasks 72→86%. [PDF pp. 5–6](https://arxiv.org/pdf/2612.51192v1#page=5).

Not general second-order transfer; narrow manipulation and video-groundable tasks, task-aware adaptation without actual action demonstrations, finite trials, no independent better-improver comparison. Retain separate from admitted content until exact canonical bytes can be published; compare Dream-RSI, EnvHarness and ReAscent after admission.
