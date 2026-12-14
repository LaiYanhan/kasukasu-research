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

Conduct an adversarial, strictly read-only theoretical and engineering feasibility audit of `research/method-tree.md` across 7 dimensions, rotating any closed prior review round to cold archive and writing active findings to `research/review.md`.

## Zero-Error Startup, Scripts & Optional References

- **Do NOT read `references/*.md` on startup**: The 7 audit dimensions, severity/evidence calibration rules, and canonical `research/review.md` schema are inlined below.
- Bundled scripts:
  - [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) — Read-only structural & citation check on `research/method-tree.md`.
  - [`scripts/ksks_review_rotate.py`](scripts/ksks_review_rotate.py) — Safe hot-to-cold rotation of `research/review.md` into `research/reviews/archive/review-NNN.md`.
- Optional deep references (open ONLY if you want expanded audit prompts; if reading `references/` fails due to a sandbox or symlink boundary, continue directly with the inlined 7-dimension checklist below without retrying):
  - [`references/review-checklist.md`](references/review-checklist.md)
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/method-tree-schema.md`](references/method-tree-schema.md)
- **Zero-Error Workspace Discovery**: List the project root and `research/` directory first before reading files so missing optional files (`review.md`, `experiments/index.md`) never trigger read errors.

---

## Strict Read-Only RBAC & Language Mirroring

- **Language Mirroring**: Converse and write critique prose in the **researcher's active language**. Keep YAML frontmatter keys, `## R-NNN` headings, field labels, and all enum tokens in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **STRICTLY READ-ONLY ON METHOD & CODE**:
  - **Reads** (if present): `research/research-goal.md`, `research/method-tree.md` (incl. `Graveyard`), `research/literature/index.md` (+ `notes/`), `experiments/index.md`.
  - **Writes**: `research/review.md` (after rotating any closed prior round), `research/status.md`.
  - **FORBIDDEN**: **NEVER modify `research/method-tree.md`**, `research/research-goal.md`, `research/experiment-plan.md`, `experiments/exp-NNN/*`, or source code — report every defect inside `research/review.md` for `ksks-revise`. **NEVER read `research/reviews/archive/*`** unless explicitly asked (Cold Archive Isolation).

---

## Execution Workflow

### Step 1 — Non-Failing Pre-Flight Check & Structural Lint
1. Inspect workspace root -> `research/`:
   - **Graceful Stage-Mismatch Fast-Path**: If `research/method-tree.md` does not exist yet, do NOT fail — offer a quick informal critique of whatever idea/draft the user shared in chat and recommend `ksks-explore` (for `L0` goal scoping) or `ksks-design` (to create `research/method-tree.md`) in one line.
2. If invoked inside the same long conversation that authored `method-tree.md`, note in one sentence that a fresh session or second model gives stronger adversarial independence, then proceed immediately.
3. Run `ksks_tree_lint.py` (read-only):
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Manual Fallback**: Check frontmatter, unique `M-*` IDs, `Confirmed` -> single matching `[Selected]`, `Deferred-To-Exp` -> non-`N/A` criteria, valid `Cross-Dependencies`, and verified citations. Log any lint defects as review issues rather than editing `method-tree.md`.

**Completion Criterion**: `method-tree.md` verified present and lint-audited without modifying it.

### Step 2 — Hot-to-Cold Review Rotation (`ksks_review_rotate.py`)
Keep `research/review.md` strictly hot (single latest round only):
- **If `research/review.md` does not exist** (and `research/reviews/archive/` is absent): `review_round = 1`, starting issue ID = `R-001` (or run `ksks_review_rotate.py` to confirm).
- **If `research/review.md` exists** (or `research/reviews/archive/` exists):
  - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_review_rotate.py --research-dir research`
  - **Windows**: `python <this-skill-dir>/scripts/ksks_review_rotate.py --research-dir research`
  - **Exit Code `2` (`Status: Open` Issues Remain)**: **STOP & CONFIRM** — warn the user which `R-NNN` issues are still `Open`, recommend running `ksks-revise` first, and pass `--force` ONLY if the user explicitly confirms archiving the unfinished round.
  - **Manual Fallback**: When zero `Open` issues remain, move `research/review.md` to `research/reviews/archive/review-NNN.md` (3-digit zero-padded) and continue `R-NNN` monotonically from `max(existing R-NNN) + 1`.

**Completion Criterion**: `review_round` and monotonic starting `R-NNN` obtained cleanly.

### Step 3 — Seven-Dimension Adversarial Audit & Calibration
Audit `research/method-tree.md` across all **7 dimensions**:
1. **`Goal-Alignment`**: Does `L1`/`L2` solve `L0` in `research-goal.md` without violating non-goals or constraints?
2. **`Novelty-Overlap`**: Check `literature/index.md` (plus 1–3 targeted verification searches if coverage looks thin) for direct overlap with published methods. Never base a `Blocker` or `Proven-Error` solely on `Unverified-Memory` (`[UNVERIFIED]`).
3. **`Mathematical-Soundness`**: Objective boundedness, trivial collapse/degenerate optima, estimator bias/consistency, probabilistic assumptions.
4. **`Module-Compatibility`**: Shapes, normalization/distribution contracts across `Cross-Dependencies`, stage ordering, and non-regression against `Graveyard` `D-NNN` entries.
5. **`Trainability`**: End-to-end gradient flow, discrete/non-differentiable ops, estimator variance, multi-loss scale dominance, sample complexity.
6. **`Engineering-Feasibility`**: Asymptotic VRAM/wall-clock cost vs. hardware constraints; under-specified equations/interfaces that would force guesswork in `ksks-exp-init`.
7. **`Experimental-Testability`**: Falsifiable intermediate node probes, quantitative thresholds on `Deferred-To-Exp` nodes, clean single-node ablations.

**Strict Calibration**:
- `Evidence Type`: `Proven-Error` (demonstrable math/interface contradiction, broken gradient, or verified paper refutation) | `Grounded-Risk` (literature-backed or analytical regime risk) | `Testable-Hypothesis` (plausible conjecture needing empirical check).
- `Severity`: `Blocker` (invalidates training/evaluation or duplicates prior work) | `Major` | `Minor` | `Suggestion`.

**Completion Criterion**: All vulnerabilities audited and calibrated with `[Literature-Fact]`, `[Theoretical-Derivation]`, `[Research-Hypothesis]`, or `[Empirical-Fact]`.

### Step 4 — Write `research/review.md`, Update `status.md` & Route
Write `research/review.md` using the canonical schema below, update `research/status.md` (<= 50 lines), confirm `research/method-tree.md` is untouched, and recommend `ksks-revise` (or `ksks-exp-init` / `ksks-exp-revise` if zero `Blocker`/`Major` issues were found).

---

## Inlined Canonical `research/review.md` Schema

```markdown
---
review_round: 1
target_method_version: v0.2
created_at: YYYY-MM-DD
reviewer_skill: ksks-review
next_issue_id: R-003
---

# Theoretical & Feasibility Review — Round 1

## Executive Summary
- **Target Method Version**: `v0.2`
- **Issue Counts**: `1` Blocker, `1` Major, `0` Minor, `0` Suggestion
- **Readiness Verdict**: Resolve R-001 before starting experiments.

## R-001
- **Node**: `M-2.1`
- **Dimension**: Goal-Alignment | Novelty-Overlap | Mathematical-Soundness | Module-Compatibility | Trainability | Engineering-Feasibility | Experimental-Testability
- **Severity**: Blocker | Major | Minor | Suggestion
- **Evidence Type**: Proven-Error | Grounded-Risk | Testable-Hypothesis
- **Estimated Impact Layer**: L0 | L1 | L2 | L3 | L4
- **Issue**: <Concise one-sentence problem statement>
- **Justification**: <Derivation or verified citation Pxxx (`Verified-FullText`)>
- **Blast Radius**: `M-2.1`, `M-3.1`
- **Candidate Remedies**:
  1. ...
  2. ...
- **Suggested Verification**: ...
- **Status**: Open
- **Resolution Note**: Pending `ksks-revise`.
```
*(Set frontmatter `next_issue_id` to `R-<last_used + 1>`.)*
