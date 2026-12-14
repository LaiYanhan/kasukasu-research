---
name: ksks-review
description: Perform an independent, read-only theoretical and feasibility audit of research/method-tree.md before experiments or after major revisions, writing research/review.md. Use to audit goal alignment, novelty, soundness, and trainability. Do not use for code debugging.
license: MIT
metadata:
  suite: kasukasu-research
  stage: review
  version: "1.0"
---

# `ksks-review` — Stage D: Independent Read-Only Theoretical & Feasibility Review

Conduct an adversarial, strictly read-only theoretical and engineering feasibility audit of `research/method-tree.md` across 7 dimensions, rotating any closed prior review round to cold archive and writing the active findings to `research/review.md`.

## Bundled References & Scripts

- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, strict RBAC, cold-archive isolation, and 4-way evidence labeling.
- [`references/method-tree-schema.md`](references/method-tree-schema.md) — Canonical `research/method-tree.md` schema and parser invariants.
- [`references/review-checklist.md`](references/review-checklist.md) — Seven-dimension audit playbook and `Severity` / `Evidence Type` calibration rules.
- [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) — Deterministic structural & citation linter for `research/method-tree.md`.
- [`scripts/ksks_review_rotate.py`](scripts/ksks_review_rotate.py) — Safe hot-to-cold rotation of `research/review.md` into `research/reviews/archive/review-NNN.md`.

---

## Language Mirroring & File Hygiene

- Converse and write issue descriptions, justifications, and remedies in the **researcher's active language**.
- Keep YAML frontmatter keys, `## R-NNN` headings, field labels (`- **Node**:`, `- **Dimension**:`, `- **Severity**:`, `- **Evidence Type**:`, `- **Estimated Impact Layer**:`, `- **Status**: Open`, `- **Resolution Note**:`), and all enum values in **canonical ASCII**.
- Write `research/review.md` and `research/status.md` in **UTF-8 without BOM**, **LF (`\n`)**, with **POSIX (`/`)** paths.

---

## Strict Role-Based Access Control (READ-ONLY ON METHOD & CODE)

- **Reads**:
  - `research/research-goal.md`
  - `research/method-tree.md` (including `## Dead-Ends & Rejected Decisions (Graveyard)`)
  - `research/literature/index.md` and `research/literature/notes/*`
  - `experiments/index.md` (if auditing a mid-study `L1`/`L2` revision)
- **Writes**:
  - `research/review.md` (after rotating any prior round to `research/reviews/archive/review-NNN.md`)
  - `research/status.md`
- **STRICTLY FORBIDDEN**:
  - **NEVER modify `research/method-tree.md`**, `research/research-goal.md`, `research/experiment-plan.md`, `experiments/exp-NNN/*`, or any codebase file — even to fix an obvious typo or lint error! Report every defect inside `research/review.md` for `ksks-revise`.
  - **NEVER read `research/reviews/archive/*`** unless the user explicitly asks you to inspect historical raw review logs (Invariant 7: Cold Archive Isolation).

---

## Execution Workflow

### Step 1 — Session Independence Check & Structural Lint
1. If `ksks-review` is invoked inside a long ongoing design conversation where you authored `method-tree.md`, note in one sentence that running `ksks-review` in a fresh session (or second model) gives stronger adversarial independence, then proceed immediately as requested without blocking.
2. Run `ksks_tree_lint.py` (read-only check) to surface any schema, cross-dependency, or unverified-citation violations first:
   - **Linux / macOS**:
     ```bash
     python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Windows**:
     ```powershell
     python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Manual Sandbox Fallback**: If shell execution is restricted, run the 8 checks in `references/method-tree-schema.md` manually. Record any lint errors as formal review issues in Step 4 rather than editing `method-tree.md`.

**Completion Criterion**: Structural integrity and citation verification tiers checked without touching `method-tree.md`.

### Step 2 — Hot-to-Cold Review Rotation (`ksks_review_rotate.py`)
Check and rotate any existing `research/review.md` so `research/review.md` always holds ONLY the single active review round:
- **Linux / macOS**:
  ```bash
  python3 <this-skill-dir>/scripts/ksks_review_rotate.py --research-dir research
  ```
- **Windows**:
  ```powershell
  python <this-skill-dir>/scripts/ksks_review_rotate.py --research-dir research
  ```
- **Handling Exit Code `2` (`Status: Open` Issues Remain)**:
  - `ksks_review_rotate.py` refuses rotation when unresolved `Status: Open` issues exist in `research/review.md`.
  - **STOP & CONFIRM**: Warn the user which `R-NNN` issues are still `Open`, recommend resolving them via `ksks-revise` first, and pass `--force` ONLY if the user explicitly confirms archiving the unfinished round anyway.
- **Manual Sandbox Fallback**: If shell execution is blocked and `research/review.md` exists with zero `Open` issues, move it to `research/reviews/archive/review-NNN.md` (3-digit zero-padded round) and set `next_issue_id` to `max(existing R-NNN) + 1` (starting at `review_round: 1`, `R-001` if none exists).

**Completion Criterion**: `next_round` and starting monotonic `R-NNN` counter obtained cleanly.

### Step 3 — Seven-Dimension Adversarial Audit
Read [`references/review-checklist.md`](references/review-checklist.md) and audit `research/method-tree.md` thoroughly across all 7 dimensions:
1. `Goal-Alignment`: Does `L1`/`L2` genuinely answer `L0` in `research-goal.md` without violating non-goals or constraints?
2. `Novelty-Overlap`: Cross-check `literature/index.md` (and run targeted 3-tier verification searches if needed) for direct overlap with published methods. Never assert `Blocker` / `Proven-Error` from `Unverified-Memory` leads (`[UNVERIFIED]`).
3. `Mathematical-Soundness`: Objective boundedness, degenerate optima, estimator consistency, probabilistic assumptions.
4. `Module-Compatibility`: Tensor shapes, distributional interfaces across `Cross-Dependencies`, stage ordering, and non-regression against `Graveyard` `D-NNN` entries.
5. `Trainability`: End-to-end gradient flow, discrete operations, variance, loss-scale dominance, sample efficiency.
6. `Engineering-Feasibility`: VRAM/compute complexity vs. hardware budget, under-specified implementation gaps.
7. `Experimental-Testability`: Falsifiable intermediate probes, concrete metrics on `Deferred-To-Exp` nodes, clean ablation baselines.

Strictly calibrate `Evidence Type` (`Proven-Error` vs `Grounded-Risk` vs `Testable-Hypothesis`) and `Severity` (`Blocker` vs `Major` vs `Minor` vs `Suggestion`) per `references/review-checklist.md`.

**Completion Criterion**: Every genuine theoretical, compatibility, or feasibility vulnerability identified and calibrated with 4-way evidence tags.

### Step 4 — Write Active `research/review.md`
Write `research/review.md` with YAML frontmatter (`review_round`, `target_method_version`, `created_at`, `reviewer_skill: ksks-review`, `next_issue_id: R-<last+1>`), an `## Executive Summary`, and canonical `## R-NNN` blocks (continuing monotonically from Step 2's `next_issue_id`):

```markdown
## R-004
- **Node**: `M-3.2`
- **Dimension**: Trainability
- **Severity**: Blocker
- **Evidence Type**: Proven-Error
- **Estimated Impact Layer**: L3
- **Issue**: ...
- **Justification**: ...
- **Blast Radius**: `M-3.2`, `M-2.1`
- **Candidate Remedies**:
  1. ...
  2. ...
- **Suggested Verification**: ...
- **Status**: Open
- **Resolution Note**: Pending `ksks-revise`.
```

If zero `Blocker` or `Major` flaws are found, still record any `Minor`/`Suggestion` checks honestly and state clearly in `Executive Summary` that the method tree is ready for experiment bootstrap (`ksks-exp-init`) or incremental execution (`ksks-exp-revise`).

**Completion Criterion**: `research/review.md` written cleanly; `research/method-tree.md` confirmed unmodified.

### Step 5 — Update Dashboard & Route Next Stage
1. Update `research/status.md` (<= 50 lines) with active `review_round`, counts by severity, and readiness verdict.
2. Present a concise executive digest of findings to the user and recommend `ksks-revise` to triage open `R-NNN` issues (or `ksks-exp-init` / `ksks-exp-revise` if zero `Blocker`/`Major` issues exist and the user approves moving forward).
