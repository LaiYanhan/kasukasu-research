---
name: ksks-design
description: Design the high-level L1/L2 methodology backbone and initialize research/method-tree.md with clear module boundaries and dataflow. Use after research-goal.md is confirmed. Do not use for fine-grained hyperparameters or implementation code.
license: MIT
metadata:
  suite: kasukasu-research
  stage: design
  version: "1.0"
---

# `ksks-design` — Stage B: Method Backbone Design (`L1` / `L2`)

Translate a confirmed `L0` research goal (`research/research-goal.md`) into a coherent `L1` core mechanism and `L2` module decomposition, initializing `research/method-tree.md` (`v0.1`) with explicit interfaces, backup candidates, and decision boundaries.

## Bundled References & Scripts

- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, RBAC, 3-tier literature verification, and language mirroring.
- [`references/method-tree-schema.md`](references/method-tree-schema.md) — Canonical `research/method-tree.md` parser contract, `L0`–`L4` layers, FSM rules, and Graveyard table schema.
- [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) — Deterministic structural and citation linter for `research/method-tree.md`.

---

## Language Mirroring & File Hygiene

- Converse and write methodological rationales in the **researcher's active language**.
- Keep frontmatter keys, `### M-<id>` headings, `- **Layer**:`, `- **Status**:`, `- **Selected**:`, `- **Goal**:`, `####` subsections, candidate tags (`[Selected]`, `[Candidate]`, `[Rejected]`, `[Proposed]`, `[Superseded]`), and `## Dead-Ends & Rejected Decisions (Graveyard)` in **canonical ASCII**.
- Save all files in **UTF-8 without BOM**, **LF (`\n`)**, with **POSIX (`/`)** paths.

---

## Role-Based Access Control (RBAC)

- **Reads**: `research/research-goal.md`, `research/literature/index.md`, `research/status.md`, and existing `research/method-tree.md` (if restructuring).
- **Writes** (only after explicit user confirmation):
  - `research/method-tree.md`
  - `research/literature/index.md` (if new backbone references are verified)
  - `research/status.md`
- **Forbidden**:
  - Do NOT silently modify `research/research-goal.md` (if `L0` must change, pause and escalate to `ksks-explore`).
  - Do NOT write `research/review.md`, `experiments/`, or project implementation code.
  - Do NOT read `research/reviews/archive/` unless explicitly requested by the user.

---

## Execution Workflow

### Step 1 — Pre-Flight Goal &Constraint Audit
1. Read `research/research-goal.md` and `research/literature/index.md`.
   - If `research/research-goal.md` is missing or its `L0` goal is still unconfirmed, pause and advise running `ksks-explore` first (unless the user explicitly asks to draft from an inline L0 summary).
2. If `research/method-tree.md` already exists, inspect its `## Dead-Ends & Rejected Decisions (Graveyard)` and `[Rejected]`/`[Superseded]` entries so you never re-propose previously invalidated mechanisms whose failure conditions still hold.

**Completion Criterion**: Confirmed `L0` problem, constraints, verified `Pxxx` literature, and any prior dead-ends loaded.

### Step 2 — Propose & Converge on `L1` Core Framework (`STOP & CONFIRM`)
1. Formulate **2–3 distinct, literature-grounded `L1` methodological frameworks** capable of solving the `L0` bottleneck under stated compute and data constraints.
   - If additional papers are needed, follow the 3-tier acquisition rules (`references/research-protocol.md`); never rely solely on `Unverified-Memory` (`[UNVERIFIED]`) for a primary candidate.
2. For each `L1` candidate, clearly present:
   - Core mathematical/algorithmic mechanism and exact locus of novelty.
   - Evidence labels (`[Literature-Fact]`, `[Theoretical-Derivation]`, `[Research-Hypothesis]`).
   - Primary failure risks and compute implications.
3. **Progressive Grilling (`STOP & CONFIRM` — Gate 1)**:
   - Ask the user to select an `L1` direction, blend elements, or propose a custom alternative (one focused decision turn).
   - Wait for explicit confirmation before marking any `L1` node `Confirmed` / `[Selected]`.
   - Keep viable runner-up frameworks as `[Candidate]` (with `Activation Condition`) and ruled-out frameworks as `[Rejected]` (with `Rejection Condition`) or `Graveyard` `D-NNN` rows.

**Completion Criterion**: User explicitly confirms the `L1` core mechanism.

### Step 3 — Decompose `L2` Modules, Dataflow & Decision Boundaries (`STOP & CONFIRM`)
1. Break the confirmed `L1` framework into clean `L2` functional modules and training/inference stages:
   - Assign permanent, layer-decoupled node IDs (`M-1` for `L1` core framework; `M-2`, `M-2.1`, `M-3`, ... for `L2` modules and deferred `L3` sub-decisions). Remember: `M-*` IDs never change even if a node's `Layer` is later promoted or demoted.
   - Draft an end-to-end `## Backbone Overview & Dataflow` section showing exact inputs, latent tensors/messages, losses, and stage order across `M-*` nodes.
   - For every `L1`/`L2` node, define `#### Decision Boundaries` (`Responsibility`, `Method Boundary`, `Dependency Boundary`) and `#### Cross-Dependencies`.
   - Create `Status: Draft` placeholder nodes (`Selected: None`) for `L3`/`L4` algorithmic details that belong to `ksks-refine` rather than prematurely locking unvetted details.
2. **Progressive Grilling (`STOP & CONFIRM` — Gate 2)**:
   - Present the `L2` module decomposition and dataflow diagram; verify interface contracts with the user (one module boundary cluster per turn if non-trivial).
   - Wait for explicit confirmation before writing `Confirmed` `L2` selections to disk.

**Completion Criterion**: User explicitly approves the `L2` module decomposition and node boundaries.

### Step 4 — Write `research/method-tree.md` & Run Deterministic Lint
1. Write `research/method-tree.md` (`method_version: v0.1`, or incremented version if revising backbone) strictly following [`references/method-tree-schema.md`](references/method-tree-schema.md), including `## Dead-Ends & Rejected Decisions (Graveyard)` at the bottom.
2. Run the bundled deterministic linter from this skill's `scripts/` directory:
   - **Linux / macOS**:
     ```bash
     python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Windows**:
     ```powershell
     python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Manual Sandbox Fallback**: If shell execution is restricted, apply all 8 checks in Section 6 of `references/method-tree-schema.md` manually and report verification results.
3. Fix any structural, cross-dependency, or citation errors until `ksks_tree_lint.py` exits `0`.

**Completion Criterion**: `research/method-tree.md` passes `ksks_tree_lint.py` with 0 errors.

### Step 5 — Update Dashboard & Route Next Stage
1. Update `research/status.md` (<= 50 lines) with `method_version`, counts of `Confirmed` vs `Draft` nodes, open `L3` design items, and recommended next skill.
2. Recommend `ksks-refine` to resolve `Draft` `L2`/`L3` technical nodes one by one (or `ksks-review` if all critical nodes are already confirmed).
