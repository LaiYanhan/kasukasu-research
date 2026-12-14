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

## Bundled References & Scripts

- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, human decision sovereignty, negative-knowledge distillation, and cold-archive isolation.
- [`references/method-tree-schema.md`](references/method-tree-schema.md) — Canonical `research/method-tree.md` node FSMs, `[Superseded]`/`[Rejected]` rules, and Graveyard table contract.
- [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) — Deterministic Method Tree structural and citation linter.

---

## Language Mirroring & File Hygiene

- Converse and write resolution rationales in the **researcher's active language**.
- Keep all YAML frontmatter keys, `### M-<id>` and `## R-NNN` headings, Graveyard `D-NNN` IDs, node/issue `Status` enums, and candidate tags in **canonical ASCII**.
- Save all modified files in **UTF-8 without BOM**, **LF (`\n`)**, with **POSIX (`/`)** paths.

---

## Role-Based Access Control (RBAC)

- **Reads**: Active `research/review.md`, `research/method-tree.md`, `research/research-goal.md`, `research/literature/index.md` (+ `notes/`), `research/status.md`.
- **Writes** (only after explicit user confirmation):
  - `research/method-tree.md` (including `## Dead-Ends & Rejected Decisions (Graveyard)`)
  - `research/review.md` (`- **Status**:` and `- **Resolution Note**:` fields ONLY — never rewrite the reviewer's original critique!)
  - `research/literature/index.md` (if new papers are verified while crafting a remedy)
  - `research/status.md`
- **Forbidden**:
  - Do NOT silently edit `research/research-goal.md` (any `L0` impact requires explicit escalation to `ksks-explore`).
  - Do NOT modify `experiments/` or project source code (`ksks-exp-revise` handles code updates after theory settles).
  - Do NOT read `research/reviews/archive/*` unless explicitly instructed by the user.

---

## Execution Workflow

### Step 1 — Critical Premise & Blocker Scan First
1. Read `research/review.md` and `research/method-tree.md`. Collect all issues with `- **Status**: Open`.
2. **Surface Premise-Breaking Flaws Immediately**:
   - Check for any `Severity: Blocker` or `L0`/`L1` `Proven-Error` first.
   - Present an upfront triage map grouping open `R-NNN` issues so the researcher never wastes turns tuning `L3`/`L4` details on a broken `L1` premise.
   - If an `L0` goal contradiction is valid, pause immediately and ask whether to escalate to `ksks-explore` before touching lower layers.

**Completion Criterion**: All `Open` review items inventoried; any `L0`/`L1` blockers surfaced upfront.

### Step 2 — Independent Sanity Evaluation of Reviewer Claims
Reviewers can be overly conservative or mistaken. For each `R-NNN` issue (or tightly coupled issue cluster) you bring to the user:
1. Evaluate independently whether the critique holds mathematically and empirically (`[Literature-Fact]`, `[Theoretical-Derivation]`, `[Research-Hypothesis]`).
   - If additional literature verification is required, follow the 3-tier acquisition rule (`references/research-protocol.md`) and never accept or refute a `Blocker` using `Unverified-Memory` (`[UNVERIFIED]`) alone.
2. State clearly whether you recommend **Accepting**, **Partially-Accepting**, **Deferring to Experiment** (`Deferred-To-Exp`), or **Rejecting** the reviewer's claim, and explain why.

**Completion Criterion**: Objective technical assessment prepared for the active `R-NNN` item.

### Step 3 — Minimal-Impact Triage Loop (`STOP & CONFIRM`)
Once `L0`/`L1` validity is secure, resolve issues one focused decision cluster per turn using **minimal-impact escalation (`L4` -> `L3` -> `L2` -> `L1` -> `L0`)**:
1. Prefer a localized `L4`/`L3` fix if it provably eliminates the flaw without breaking `Decision Boundaries`; escalate to `L2` or `L1` restructuring only when lower-layer remedies are insufficient.
2. **Check Existing `[Candidate]` Backups First**: Before inventing brand-new mechanisms, inspect retained `[Candidate]` options in the affected `M-*` node(s) and check `Graveyard` `D-NNN` entries to avoid repeating prior dead-ends.
3. **STOP & CONFIRM**: Present 2–3 concrete resolution options (including rejecting the critique if invalid, or setting `Deferred-To-Exp` with a crisp diagnostic threshold) and wait for the researcher's explicit choice before mutating `method-tree.md`.

**Completion Criterion**: Explicit user resolution confirmed for each `Open` `R-NNN` issue.

### Step 4 — Mandatory Negative-Knowledge Distillation & Artifact Updates
Before closing any `R-NNN` issue that replaces a `[Selected]` choice or overturns a broader mechanism, distill negative knowledge so fresh sessions never repeat failed ideas:
1. **Node-Level Distillation**: Transition the replaced `[Selected]` option to `[Superseded]` (or ruled-out remedy to `[Rejected]`) and write its exact **Rejection / Failure Condition** under `#### Candidates`.
2. **Graveyard Distillation (`D-NNN`)**: Whenever an `L1`/`L2` mechanism, cross-module design, or deleted node concept is overturned, append a concise row to `## Dead-Ends & Rejected Decisions (Graveyard)` at the bottom of `research/method-tree.md`:
   - `ID`: Next sequential `D-001`, `D-002`, ...
   - `Rejected Idea / Mechanism`, `Failure / Rejection Condition`, `Re-open Trigger`, and `Source` (e.g., `` `review-001` / `R-002` ``).
3. **Cross-Dependency Audit**: Verify all `M-*` neighbors in `#### Cross-Dependencies` remain consistent with the updated node contracts (keeping `M-*` IDs immutable even if a `Layer` changed).
4. **Close Issues in `research/review.md`**:
   - Update each resolved issue's `- **Status**:` to `Accepted`, `Partially-Accepted`, `Rejected`, or `Deferred-To-Exp`.
   - Fill `- **Resolution Note**:` with a concise summary referencing the updated `M-ID`, new `method_version`, and where any rejected approach was distilled (e.g., `Distilled in M-2.1 [Superseded] and Graveyard D-002`).
5. Increment `method_version` and update `last_updated` / `last_updated_by: ksks-revise` in `research/method-tree.md`.

**Completion Criterion**: All user-confirmed revisions, `[Superseded]` conditions, Graveyard `D-NNN` rows, and `review.md` resolution notes written cleanly.

### Step 5 — Deterministic Lint, Dashboard Update & Routing
1. Run `ksks_tree_lint.py` to confirm zero structural or citation defects:
   - **Linux / macOS**:
     ```bash
     python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Windows**:
     ```powershell
     python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Manual Sandbox Fallback**: Apply Section 6 of `references/method-tree-schema.md` manually if shell execution is unavailable.
2. Update `research/status.md` (<= 50 lines) showing `0` `Open` issues (or remaining count if paused mid-triage) and new `method_version`.
3. **Next-Skill Routing**:
   - If `L1` or `L2` underwent structural changes, recommend another independent `ksks-review` round (ideally in a fresh session).
   - If revisions are complete and no experiments exist yet, recommend `ksks-exp-init` once the user confirms transitioning to experiments.
   - If mid-study experiments (`experiments/exp-001+`) already exist, recommend `ksks-exp-revise` to execute a controlled diff run.
