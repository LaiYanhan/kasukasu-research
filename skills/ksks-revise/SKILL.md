---
name: ksks-revise
description: Triage open issues in research/review.md with the user, revise research/method-tree.md via minimal-impact escalation, and distill rejected ideas into the Dead-Ends Graveyard. Use after ksks-review. Do not use for ad-hoc code fixes or paper drafting.
license: MIT
metadata:
  suite: kasukasu-research
  stage: revise
  version: "1.0"
---

# `ksks-revise` — Stage E: Review Triage, Minimal-Impact Revision & Distillation

Collaboratively triage open issues in active `research/review.md`, apply user-confirmed fixes to `research/method-tree.md` using minimal-impact escalation, and distill overturned mechanisms into node history and the `Dead-Ends & Rejected Decisions (Graveyard)` table.

## Zero-Error Startup, Scripts & Optional References

- **Do NOT read `references/*.md` on startup**: All triage, distillation, and schema contracts are inlined below so Turn 1 runs without extra reference reads.
- Bundled linter (run in Step 5 after updating `research/method-tree.md`):
  - [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py)
- Optional deep references (open ONLY for edge-case lookups; if blocked by a sandbox or symlink boundary, continue directly with the inlined contracts below without retrying):
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/method-tree-schema.md`](references/method-tree-schema.md)
- **Zero-Error Workspace Discovery**: List the project root and `research/` first; verify `research/review.md` and `research/method-tree.md` exist before calling `read_file`.

---

## Core Governance & Role-Based Access Control (RBAC)

- **Language Mirroring**: Converse and write resolution rationales in the **researcher's active language**. Keep YAML keys, `### M-<id>` and `## R-NNN` headings, Graveyard `D-NNN` IDs, node/issue `Status` enums, and candidate tags in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **RBAC**:
  - **Reads** (if present): `research/review.md`, `research/method-tree.md`, `research/research-goal.md`, `research/literature/index.md` (+ `notes/`), `research/status.md`.
  - **Writes** (only after explicit user confirmation):
    - `research/method-tree.md` (including `## Dead-Ends & Rejected Decisions (Graveyard)`)
    - `research/review.md` (`- **Status**:` and `- **Resolution Note**:` fields ONLY — never rewrite the reviewer's original critique!)
    - `research/literature/index.md` (for newly verified papers) and `research/status.md`
  - **Forbidden**: Do NOT silently edit `research/research-goal.md` (`L0` escalates to `ksks-explore`), modify `experiments/` or source code (`ksks-exp-revise` owns code edits), or read `research/reviews/archive/*` unless asked.

---

## Execution Workflow

### Step 1 — Non-Failing Pre-Flight Check & Critical Blocker Scan
1. Inspect workspace root -> `research/`:
   - **Graceful Stage-Mismatch Fast-Path**: If `research/review.md` does not exist yet, do NOT fail — if the user wants to refine `method-tree.md` directly, point them to `ksks-refine` (or offer to run `ksks-review` first) while answering any immediate methodological question in chat.
2. Read `research/review.md` and `research/method-tree.md`; collect all issues with `- **Status**: Open`.
3. **Surface Premise-Breaking Flaws Immediately**:
   - Check for `Severity: Blocker` or `L0`/`L1` `Proven-Error` first so the researcher never wastes turns tuning `L3`/`L4` details on a broken `L1` premise.
   - If an `L0` contradiction holds, pause and ask whether to escalate to `ksks-explore`.

**Completion Criterion**: All `Open` `R-NNN` issues inventoried; any `L0`/`L1` blockers surfaced upfront.

### Step 2 — Independent Sanity Evaluation of Reviewer Claims
Reviewers can be mistaken. For each active `R-NNN` item (or coupled cluster):
1. Evaluate independently whether the critique holds mathematically and empirically (`[Literature-Fact]`, `[Theoretical-Derivation]`, `[Research-Hypothesis]`). Run at most 1–3 targeted verification lookups if needed, and never accept or refute a `Blocker` using `Unverified-Memory` (`[UNVERIFIED]`) alone.
2. State whether you recommend **Accepting**, **Partially-Accepting**, **Deferring to Experiment** (`Deferred-To-Exp`), or **Rejecting** the claim, and why.

**Completion Criterion**: Objective technical assessment prepared for the active `R-NNN` item.

### Step 3 — Minimal-Impact Triage Loop (`STOP & CONFIRM`)
Once `L0`/`L1` validity is secure, resolve one decision cluster per turn via **minimal-impact escalation (`L4` -> `L3` -> `L2` -> `L1` -> `L0`)**:
1. Prefer a localized `L4`/`L3` fix if it provably eliminates the flaw within `Decision Boundaries`; escalate to `L2`/`L1` only when lower-layer remedies fail.
2. **Check Retained `[Candidate]` Backups First** inside the affected `M-*` node(s) and check `Graveyard` `D-NNN` rows so prior dead-ends are never repeated.
3. **`STOP & CONFIRM`**: Present 2–3 concrete remedies (or rejecting the critique / marking `Deferred-To-Exp` with an explicit diagnostic threshold) and wait for the researcher's confirmation before editing files.

**Completion Criterion**: Explicit user resolution confirmed for the active `R-NNN` issue(s).

### Step 4 — Mandatory Negative-Knowledge Distillation & Artifact Updates
1. **Node Distillation**: Transition any replaced `[Selected]` option to `[Superseded]` (or ruled-out remedy to `[Rejected]`) and record its exact **Rejection / Failure Condition** under `#### Candidates`.
2. **Graveyard Distillation (`D-NNN`)**: Whenever an `L1`/`L2` mechanism or cross-module design is overturned, append a row to `## Dead-Ends & Rejected Decisions (Graveyard)` at the bottom of `research/method-tree.md`:
   `| D-002 | <Rejected Mechanism> | <Exact Failure / Rejection Condition> | <Re-open Trigger> | \`review-001\` / \`R-002\` |`
3. **Cross-Dependency Audit**: Verify all `M-*` neighbors in `#### Cross-Dependencies` match updated contracts (keeping `M-*` IDs immutable even if `Layer` changed).
4. **Close Issues in `research/review.md`**:
   - Set `- **Status**:` to `Accepted` | `Partially-Accepted` | `Rejected` | `Deferred-To-Exp`.
   - Set `- **Resolution Note**:` referencing updated `M-ID`, new `method_version`, and distillation location (`Distilled in M-2.1 [Superseded] and Graveyard D-002`).
5. Increment `method_version` (`last_updated_by: ksks-revise`) in `research/method-tree.md`.

**Completion Criterion**: Confirmed revisions, `[Superseded]` conditions, Graveyard rows, and `review.md` statuses persisted.

### Step 5 — Deterministic Lint, Dashboard Update & Routing
1. Run `ksks_tree_lint.py`:
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Manual Fallback**: Verify unique `M-*` IDs, valid `Layer`/`Status`, single matching `[Selected]` on `Confirmed` nodes, non-`N/A` criteria on `Deferred-To-Exp`, valid `Cross-Dependencies`, and verified citations.
2. Update `research/status.md` (<= 50 lines).
3. Recommend another `ksks-review` round if `L1`/`L2` shifted significantly; otherwise recommend `ksks-exp-init` (if no experiments exist yet) or `ksks-exp-revise` (if `exp-001+` exists).
