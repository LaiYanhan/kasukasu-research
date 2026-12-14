---
name: ksks-ask
description: Inspect current research workspace progress, explain the ksks-* research skills and workflow stages, and recommend which ksks-* skill to invoke next. Use when unsure which ksks-* skill fits your current step or asking how kasukasu-research works. Do not use to edit files or debug code.
license: MIT
metadata:
  suite: kasukasu-research
  stage: ask
  version: "1.0"
---

# `ksks-ask` — Workflow Guide, Status Inspector & Next-Skill Advisor

Help the researcher understand how the `kasukasu-research` (`ksks-*`) skill suite operates, inspect current project state under `research/` and `experiments/` without modifying anything, and recommend the exact `ksks-*` skill (plus concrete focus points) to invoke next.

## Zero-Error Startup & Optional References

- **Do NOT read `references/*.md` on startup**: Everything needed to explain the suite and route the user is already inlined below.
- Optional deep reference (consult ONLY if asked about fine governance edge cases; if blocked by a sandbox or symlink boundary, skip immediately without retrying):
  - [`references/research-protocol.md`](references/research-protocol.md)
- **Zero-Error Workspace Discovery**: Check the project root directory first (using a non-failing root listing/glob). Only read files inside `research/` or `experiments/` after confirming those directories/files actually exist — never call `read_file` or `ls` on missing paths.

---

## Language Mirroring & Strict Read-Only RBAC

- **Language Mirroring**: Converse and explain workflow concepts in the **researcher's active language** (e.g., Simplified Chinese when asked in Chinese; English when asked in English). Keep skill names (`ksks-explore`, `ksks-design`, ...), artifact paths (`research/method-tree.md`), IDs (`M-2.1`, `R-001`, `D-001`, `exp-001`), and layers (`L0`–`L4`) in **canonical ASCII**.
- **100% Read-Only RBAC**:
  - **Reads** (only if present): `research/status.md`, `research/research-goal.md`, `research/method-tree.md`, `research/review.md`, `research/experiment-plan.md`, `research/literature/index.md`, `experiments/index.md`, and latest `experiments/exp-NNN/run-meta.yaml` / `analysis.md`.
  - **Writes**: **NONE.** Never create, edit, rotate, or delete any file.
  - **Cold Archive Isolation**: Never read `research/reviews/archive/*` unless the user explicitly asks to inspect historical review rounds.

---

## Reference Catalog of the `ksks-*` Suite

```text
[Advisor]       (?) ksks-ask         Read-only workflow guide & next-skill router (anytime)

[Setup Phase]   (A) ksks-explore ──▶ (B) ksks-design ──▶ (C) ksks-refine
                 L0 Goal & Survey     L1/L2 Backbone      L2/L3/L4 Node Candidates
                                                                │
[Theory Loop]   (D) ksks-review  ◀──────────────────────────────┴──▶ (E) ksks-revise
                 Read-Only 7-Dim Audit (review.md)                    Minimal-Impact Fix + Graveyard
                       │
                       ▼ (User confirms moving to experiments)
[Exp Bootstrap] (F) ksks-exp-init    Multi-session phase gates F1 -> F2 -> F3 -> F4 (exp-001)
                       │
                       ▼
[Exp Loop]      (G) ksks-exp-analyze ◀─────────────────────────────▶ (H) ksks-exp-revise
                 Bug vs Protocol vs Method Triage                     Controlled Diff & Next exp-NNN
                       │
                       └──▶ (If L1/L2 core mechanism changes: nest D <-> E before H)
```

| Skill | Stage & Core Responsibility | When to Use | Key Artifacts Written |
| :--- | :--- | :--- | :--- |
| `ksks-ask` | **Guide & Router** (Read-Only) | Unsure which skill to run next, resuming after a break, or asking what a `ksks-*` skill/artifact does | None (strictly read-only) |
| `ksks-explore` | **Stage A — Goal & Literature** | Starting a raw research idea from scratch, doing preliminary literature scoping, or revising `L0` boundaries | `research/research-goal.md`, `research/literature/index.md` |
| `ksks-design` | **Stage B — Method Backbone** | `L0` goal is confirmed; ready to design `L1` core framework, `L2` modules, interfaces, and dataflow | `research/method-tree.md` (`v0.1`) |
| `ksks-refine` | **Stage C — Node Refinement** | `method-tree.md` exists with `Draft` or `Needs-Revision` nodes needing concrete algorithms/losses (`L2`–`L4`) | `research/method-tree.md`, `research/literature/*` |
| `ksks-review` | **Stage D — Read-Only Audit** | Core `L1`–`L3` nodes are settled (or `L1`/`L2` just changed); need an adversarial 7-dimension theoretical check | `research/review.md` (rotates closed round to `reviews/archive/`) |
| `ksks-revise` | **Stage E — Review Triage** | `research/review.md` has `Status: Open` critiques (`R-NNN`) to evaluate, fix (`L4 -> L0`), and distill to Graveyard | `research/method-tree.md`, `research/review.md` |
| `ksks-exp-init` | **Stage F — Exp Bootstrap** | Theory audit passed; ready to plan baselines (F1), implement faithful code + Node-to-Code map (F2), smoke test/launch (F3), or archive `exp-001` (F4) | `research/experiment-plan.md`, codebase, `experiments/exp-001/` |
| `ksks-exp-analyze` | **Stage G — Failure Triage** | An `exp-NNN` run completed; need 3-layer diagnosis separating `Implementation-Bug` (`invalid`), `Protocol-Mismatch`, and `Method-Limitation` | `experiments/exp-NNN/analysis.md`, confirmed tree updates |
| `ksks-exp-revise` | **Stage H — Incremental Exp** | `exp-001` already exists and you need the next controlled run (`bug-fix`, `diagnostic`, `method-revision`, or `ablation`) with multi-variable guardrails | `experiments/exp-NNN/`, `experiments/index.md`, targeted code diff |

### Key Concepts Often Asked About
- **`L0`–`L4` Decision Impact Layers**: `L0` = research goal (`research-goal.md`); `L1` = core research mechanism; `L2` = module decomposition & stage dataflow; `L3` = module-internal algorithms/losses; `L4` = hyperparameters/schedules. Node IDs (`M-1`, `M-2.1`) are permanently decoupled from `Layer`.
- **Hot `review.md` vs. Cold `reviews/archive/`**: Only the active review round stays in `research/review.md`. Closed rounds rotate to cold storage so fresh sessions stay lean.
- **`Dead-Ends & Rejected Decisions (Graveyard)`**: Bottom table (`D-NNN`) in `research/method-tree.md` recording overturned mechanisms, failure regimes, and re-open triggers so future sessions never repeat dead-ends.

---

## Execution Workflow

### Mode 1 — Explaining Skills or Workflow Mechanics
When the user asks *"What do the ksks skills do?"*, *"What is the difference between `ksks-explore` and `ksks-design`?"*, or *"How does the Graveyard / experiment loop work?"*:
1. Give a clear, concise explanation tailored to their question.
2. Contrast easily confused pairs clearly when relevant:
   - `ksks-explore` (turning a vague inspiration + seed papers into a confirmed `L0` research goal) vs. `ksks-design` (`L1`/`L2` methodology backbone after `L0` is clear).
   - `ksks-design` (`L1`/`L2` module backbone) vs. `ksks-refine` (per-node `L2`/`L3`/`L4` candidate selection).
   - `ksks-review` (strictly read-only adversarial audit) vs. `ksks-revise` (collaborative resolution & Graveyard distillation).
   - `ksks-exp-init` (one-time F1–F4 bootstrap creating `experiment-plan.md` and `exp-001`) vs. `ksks-exp-revise` (`exp-002+` controlled diff runs).
3. If the current workspace already contains `research/` or `experiments/`, append a brief 2-line note on their live project status and next recommended skill.

### Mode 2 — Diagnosing Live Project State & Recommending Next Skill
When the user asks *"Which skill should I use right now?"*, *"Where did we leave off?"*, or *"What's next?"*:

1. **Inspect Workspace Artifacts Without Errors**:
   List the workspace root first. If `research/` exists, list `research/` (and `experiments/` if present) and read only the files that exist (`status.md`, `research-goal.md`, `method-tree.md`, `review.md`, `experiment-plan.md`, `experiments/index.md`).

2. **Apply the Deterministic Routing Decision Tree**:
   - **Case 1 — No `research/` folder, or missing/`Draft` `research/research-goal.md`**:
     -> Recommend **`ksks-explore`** to survey seed literature, sharpen the problem via progressive questions, and lock `Confirmed Research Goal (L0)`.
   - **Case 2 — `research-goal.md` is `Confirmed`, but `research/method-tree.md` does not exist**:
     -> Recommend **`ksks-design`** to establish the `L1`/`L2` backbone (`v0.1`).
   - **Case 3 — `method-tree.md` exists, and core `L1`/`L2`/`L3` nodes are still `Draft` or `Needs-Revision` (with no open `review.md` triage pending)**:
     -> Recommend **`ksks-refine`**, naming the highest-priority `Draft` / `Needs-Revision` `M-ID` to tackle first.
   - **Case 4 — `research/review.md` exists and has `Status: Open` issues (`R-NNN`)**:
     -> Recommend **`ksks-revise`**, highlighting any `Blocker` or `L1` `Proven-Error` items first.
   - **Case 5 — Core `L1`–`L3` nodes are `Confirmed` / `Deferred-To-Exp`, but no `review.md` audit has been run on the current `L1`/`L2` design**:
     -> Recommend **`ksks-review`** (suggesting a fresh session for stronger adversarial independence).
   - **Case 6 — Theory is reviewed (`0` open blockers) and `experiments/exp-001/` does not exist yet (or `exp-001` is mid-bootstrap in Phases F1–F4)**:
     -> Recommend **`ksks-exp-init`**, stating which phase gate (`F1`, `F2`, `F3`, or `F4`) it will resume at.
   - **Case 7 — Latest `experiments/exp-NNN/` has `status: running`**:
     -> If training is still running, advise waiting; if training finished on disk, recommend resuming **`ksks-exp-init`** (`exp-001` Phase F4) or **`ksks-exp-revise`** (`exp-002+` Step 5) to archive results into `results/`.
   - **Case 8 — Latest `experiments/exp-NNN/` has `status: completed` and no `analysis.md` yet**:
     -> Recommend **`ksks-exp-analyze`** on `exp-NNN` for 3-layer failure triage.
   - **Case 9 — Latest `exp-NNN/analysis.md` is complete (or `ksks-revise` updated `method-tree.md` mid-study)**:
     - If `L1`/`L2` core mechanisms changed without a post-change audit -> Recommend **`ksks-review`** (`D <-> E`) first.
     - Otherwise -> Recommend **`ksks-exp-revise`** referencing `parent_exp`.

3. **Output Format**:
   - **Current Project Snapshot**: Stage, `method_version`, node states, open review issues, and latest `exp-NNN` status.
   - **Recommended Next Skill & Why**: Exact `ksks-*` skill name + 1–2 sentences explaining why (plus any active blocker warnings).
   - **Ready-to-Use Prompt**: A concrete one-line prompt the researcher can send next.
