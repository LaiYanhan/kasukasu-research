---
name: ksks-review
description: Perform an independent, read-only theoretical and feasibility audit of research/method-tree.md before experiments or after major revisions, writing research/review.md. Use to audit goal alignment, novelty, soundness, and trainability. Do not use for code debugging.
license: MIT
metadata:
  suite: kasukasu-research
  stage: review
  version: "1.0"
---

# `ksks-review` — Independent Read-Only Theoretical & Feasibility Review

Conduct an adversarial, strictly read-only theoretical and engineering feasibility audit of `research/method-tree.md` across 7 dimensions, archiving any closed prior review round and writing active findings to `research/review.md`.

## Zero-Error Startup, Scripts & Strict Read-Only Scope

- **Do NOT read `references/*.md` on startup**: The 7 audit dimensions, calibration criteria, and `research/review.md` schema are inlined below. (Optional deep references [`references/review-checklist.md`](references/review-checklist.md), [`references/research-protocol.md`](references/research-protocol.md), and [`references/method-tree-schema.md`](references/method-tree-schema.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- Bundled scripts: [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) and [`scripts/ksks_review_rotate.py`](scripts/ksks_review_rotate.py).
- **Zero-Error Workspace Discovery**: Check project root and `research/` first so optional files (`review.md`, `knowledge/index.md`, `knowledge/insights.md`, `experiments/index.md`) are read only when present.
- **Strict Read-Only Boundary on Method & Code**: Write ONLY `research/review.md` (after rotating any closed prior round) and `research/status.md`. **Never modify `research/method-tree.md`, `research-goal.md`, `experiment-plan.md`, `experiments/`, or source code**; never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Sharp Peer-Reviewer Tone — Zero Corporate Jargon in Chat**:
   - Converse and write critique explanations in the **researcher's active language**.
   - Keep schema tokens (`L0`–`L4`, `Proven-Error`, `Grounded-Risk`, `Hot/Cold Rotation`, `RBAC`) **inside `research/review.md` fields only**. When presenting your digest to the user in chat, speak like a rigorous conference reviewer / senior labmate (*core goal mismatch*, *gradient bottleneck*, *interface mismatch between modules*, *compute risk*) rather than reciting internal enum names.
2. **Silent Bookkeeping**:
   - Run `ksks_tree_lint.py`, rotate closed prior `review.md` files, and update `status.md` **silently** — do NOT narrate *"已执行冷热归档轮转"* or *"已更新 status.md"* unless unresolved `Open` issues block rotation and require the user's decision.

---

## Execution Workflow

### Step 1 — Silent Pre-Flight & Structural Check
1. Check workspace root -> `research/`:
   - If `research/method-tree.md` does not exist yet, give a direct, constructive critique of whatever idea/goal currently exists (e.g. `research-goal.md` or the user's prompt) without writing `review.md`, and suggest sketching `method-tree.md` via `ksks-design` when they want a full formal audit.
2. If invoked inside the same long session that designed the method, mention briefly in one clause that running `ksks-review` in a fresh session or second model gives stronger independence, then proceed immediately.
3. Silently run `ksks_tree_lint.py` (read-only) on `research/method-tree.md` (`python3` on Linux/macOS, `python` on Windows; or manual schema check if sandboxed), and inspect `research/knowledge/index.md` + `research/knowledge/insights.md` (opening relevant `K-NNN`/`Pxxx` study notes read-only so verified failure modes and assumptions already uncovered in the knowledge vault inform the audit). Record any structural/citation gaps as review items rather than editing `method-tree.md`.

### Step 2 — Silent Archive Rotation (`ksks_review_rotate.py`)
Keep `research/review.md` limited to the single latest review round:
- If `research/review.md` (or `research/reviews/archive/`) exists, run `ksks_review_rotate.py --research-dir research` (`python3` on Linux/macOS, `python` on Windows).
  - **If exit code is `2` (`Status: Open` issues remain)**: Pause and tell the user plainly which `R-NNN` critiques from the last review are still unresolved; recommend discussing them in `ksks-revise` first, and pass `--force` only if the user explicitly asks to archive the unfinished round anyway.
  - **Manual Fallback**: When zero `Open` issues remain, move `research/review.md` to `research/reviews/archive/review-NNN.md` and continue `R-NNN` numbering monotonically from `max(existing R-NNN) + 1` (starting at Round 1, `R-001` if none exists).

### Step 3 — Seven-Dimension Adversarial Audit
Audit `research/method-tree.md` rigorously across all **7 dimensions**:
1. **Problem & Goal Alignment** (`Goal-Alignment`): Does the method actually attack the core bottleneck in `research-goal.md` without violating non-goals or constraints?
2. **Novelty & Prior-Work Overlap** (`Novelty-Overlap`): Cross-check `literature/index.md` (plus 1–3 targeted verification searches if coverage looks thin) for overlap with published methods. Never assert a blocking error from unverified memory alone.
3. **Mathematical Soundness** (`Mathematical-Soundness`): Objective boundedness, degenerate optima / collapse modes, estimator consistency, probabilistic assumptions.
4. **Cross-Module Compatibility** (`Module-Compatibility`): Tensor/structural contracts, normalization matching across `Cross-Dependencies`, stage ordering, and non-regression against previously discarded ideas (`Graveyard`).
5. **Trainability & Optimization** (`Trainability`): Gradient flow across discrete/non-differentiable boundaries, variance, loss-scale dominance, sample efficiency.
6. **Engineering & Compute Feasibility** (`Engineering-Feasibility`): VRAM/wall-clock scaling vs. hardware budget; under-specified details that would force guesswork during implementation.
7. **Experimental Testability** (`Experimental-Testability`): Falsifiable intermediate diagnostics, concrete thresholds on `Deferred-To-Exp` modules, clean single-module ablations.

Calibrate on-disk tags honestly: distinguish demonstrable mathematical/interface contradictions or verified paper refutations (`Proven-Error`) from concrete regime risks (`Grounded-Risk`) and empirical conjectures (`Testable-Hypothesis`), and grade `Blocker` vs `Major` vs `Minor` vs `Suggestion`.

### Step 4 — Write `research/review.md` & Present a Clean Digest
1. Write `research/review.md` using the canonical schema below and silently update `research/status.md` (<= 50 lines).
2. Present a clear, readable summary of the key findings in chat (highlighting any critical blockers first) and suggest `ksks-revise` to walk through solutions together (or `ksks-exp-init` / `ksks-exp-revise` if no blocking or major flaws were found).

---

## Canonical On-Disk `research/review.md` Schema (Exact ASCII Markers)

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
