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

## Zero-Error Startup, Scripts & Optional References

- **Do NOT read `references/*.md` on startup**: Essential governance rules and the exact `research/method-tree.md` parser schema are inlined below so Turn 1 runs with zero extra file reads.
- Bundled linter (run in Step 4 after writing `research/method-tree.md`):
  - [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py)
- Optional deep references (open ONLY for edge-case schema lookups; if reading `references/` fails due to an agent sandbox or symlink boundary, continue immediately using the inlined schema below without retrying):
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/method-tree-schema.md`](references/method-tree-schema.md)
- **Zero-Error Workspace Discovery**: List the project root directory first (never call `read_file` or `ls` on `research/...` before verifying `research/` exists in the project root).

---

## Core Governance & Role-Based Access Control (RBAC)

- **Language Mirroring**: Converse and write methodological rationales in the **researcher's active language**. Keep YAML frontmatter keys, `### M-<id>` headings, `- **Layer**:`, `- **Status**:`, `- **Selected**:`, `- **Goal**:`, `####` subsections, candidate tags (`[Selected]`, `[Candidate]`, `[Rejected]`, `[Proposed]`, `[Superseded]`), and `## Dead-Ends & Rejected Decisions (Graveyard)` in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **RBAC**:
  - **Reads** (only if present): `research/research-goal.md`, `research/literature/index.md`, `research/status.md`, `research/method-tree.md`.
  - **Writes** (only after explicit user confirmation): `research/method-tree.md`, `research/literature/index.md` (for newly verified backbone papers), `research/status.md`.
  - **Forbidden**: Do NOT silently alter an existing `research/research-goal.md`, write `research/review.md`, touch `experiments/`, edit codebase files, or read `research/reviews/archive/*`.

---

## Execution Workflow

### Step 1 — Non-Failing Pre-Flight Check & Graceful Stage-Mismatch Fast-Path
1. List the project root directory first.
   - **If `research/research-goal.md` exists and `L0` is `Confirmed`**: Read `research-goal.md`, `literature/index.md` (if present), and `method-tree.md` (if present, checking `Graveyard` so dead-ends are never re-proposed), then proceed directly to **Step 2**.
   - **Graceful Fast-Path when `research/` is uninitialized OR the user brings a raw, vague inspiration asking for preliminary survey / clarifying questions**:
     - **Do NOT stall, refuse, or burn turns debating protocol!** Researchers often invoke `ksks-design` on Day 1 with an unscoped idea.
     - Help immediately in this turn:
       1. Anchor on any seed paper/method the user mentioned first, and run **at most 2–3 targeted literature searches** (following the 3-tier verification rules: MCP/local files -> web search -> offline `[UNVERIFIED]` declaration; never fabricate citations).
       2. Map 2–3 concrete problem formulations showing how prior work operates (`[Literature-Fact]`) and where the open bottleneck lies.
       3. Ask **one** sharp scoping question to narrow the `L0` research goal, non-goals, and constraints.
       4. Add a friendly one-line tip at the end: *"Note: Since we are still shaping a raw inspiration into an `L0` research goal, you can switch to `ksks-explore` to lock `research/research-goal.md` next, or confirm your `L0` scope right here before we initialize `research/method-tree.md`."*
     - Wait for the user's reply (do NOT write `research/method-tree.md` before `L0` is clear and `L1` is confirmed).

**Completion Criterion**: Confirmed `L0` context loaded, or immediate Turn-1 `L0` scoping help delivered with zero file-not-found errors.

### Step 2 — Propose & Converge on `L1` Core Framework (`STOP & CONFIRM`)
1. Formulate **2–3 distinct, literature-grounded `L1` methodological frameworks** addressing the `L0` bottleneck within stated compute/data constraints (cap new Turn-1/Turn-2 verification searches at 2–3 focused queries; never rely solely on `Unverified-Memory` / `[UNVERIFIED]` leads for a primary option).
2. For each `L1` candidate, state:
   - Mathematical/algorithmic core and exact locus of novelty.
   - Four-way evidence tags (`[Literature-Fact]`, `[Theoretical-Derivation]`, `[Research-Hypothesis]`).
   - Primary failure regime and compute cost.
3. **Progressive Grilling (`STOP & CONFIRM` — Gate 1)**:
   - Focus on **one** decision (`L1` framework choice); invite the user to pick, combine, or propose a third option.
   - Wait for explicit confirmation before marking `L1` `[Selected]`. Keep viable backups as `[Candidate]` (`Activation Condition`) and ruled-out frameworks as `[Rejected]` (`Rejection Condition`) or `Graveyard` `D-NNN`.

**Completion Criterion**: Researcher explicitly confirms the `L1` core mechanism.

### Step 3 — Decompose `L2` Modules, Dataflow & Decision Boundaries (`STOP & CONFIRM`)
1. Break the confirmed `L1` mechanism into `L2` modules and training/inference stages:
   - Assign permanent, layer-decoupled IDs (`M-1`, `M-2`, `M-2.1`, `M-3`, ...). `M-*` IDs never change even if `Layer` (`L1`–`L4`) is later promoted or demoted.
   - Draft `## Backbone Overview & Dataflow` tracing inputs, intermediate tensors/structures, objectives, and stage order across `M-*` nodes.
   - Define `#### Decision Boundaries` (`Responsibility`, `Method Boundary`, `Dependency Boundary`) and `#### Cross-Dependencies` for each `L1`/`L2` node.
   - Leave fine `L3`/`L4` algorithmic choices as `Status: Draft` (`Selected: None`) child nodes for `ksks-refine`.
2. **`STOP & CONFIRM` — Gate 2**: Present the `L2` decomposition and interface contracts; wait for explicit user approval before writing `Confirmed` `L2` nodes.

**Completion Criterion**: Researcher approves `L2` module decomposition and dataflow.

### Step 4 — Write `research/method-tree.md` & Run Deterministic Lint
1. Write `research/method-tree.md` (`method_version: v0.1`, or incremented version) strictly matching the canonical schema below, plus any newly verified `Pxxx` rows in `research/literature/index.md`.
2. Run the bundled deterministic linter:
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Manual Sandbox Fallback**: Verify unique `M-*` IDs, valid `Layer` (`L0`–`L4`) and `Status` (`Draft`|`Confirmed`|`Deferred-To-Exp`|`Needs-Revision`|`Deprecated`), exact match between `- **Selected**:` and the single `[Selected]` candidate on `Confirmed` nodes, existing `Cross-Dependencies` targets, and zero `[Selected]` candidates relying solely on `Unverified-Memory`.
3. Update `research/status.md` (<= 50 lines) and recommend `ksks-refine` next to resolve `Draft` `L2`/`L3` nodes.

---

## Inlined Canonical `research/method-tree.md` Schema

```markdown
---
method_version: v0.1
last_updated: YYYY-MM-DD
last_updated_by: ksks-design
goal_ref: research/research-goal.md
---

# Method Tree: <Project Title>

## Backbone Overview & Dataflow
<Concise ASCII pipeline / dataflow across M-* modules>

### M-1 <L1 Core Framework Title>
- **Layer**: L1
- **Status**: Confirmed
- **Selected**: <Exact Selected Candidate Name>
- **Goal**: <One-sentence node objective>

#### Candidates
- **<Exact Selected Candidate Name>** [Selected]
  - Pros: ...
  - Risks: ...
  - Evidence: P001 (`Verified-FullText`)
  - Rationale: ...
- **<Backup Option>** [Candidate]
  - Pros: ...
  - Risks: ...
  - Activation Condition: ...
- **<Ruled-Out Option>** [Rejected]
  - Rejection Condition: ...

#### Decision Boundaries
- **Responsibility**: <Exact input -> output contract>
- **Method Boundary**: <What this locks vs. defers to L3/L4>
- **Dependency Boundary**: <Interface assumptions with linked M-* nodes>

#### Deferred Experimental Criteria
- N/A

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-2.1`

### M-2.1 <Deferred L3 Sub-Module Title>
- **Layer**: L3
- **Status**: Draft
- **Selected**: None
- **Goal**: ...

#### Candidates
- **<Initial Idea>** [Proposed]
  - Pros: ...
  - Risks: ...

#### Decision Boundaries
- **Responsibility**: ...
- **Method Boundary**: ...
- **Dependency Boundary**: ...

#### Deferred Experimental Criteria
- N/A

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-1`

## Dead-Ends & Rejected Decisions (Graveyard)

| ID | Rejected Idea / Mechanism | Failure / Rejection Condition | Re-open Trigger | Source |
| :--- | :--- | :--- | :--- | :--- |
| D-001 | <Overturned framework or N/A placeholder> | <Why it fails under current setting> | <Condition to revisit> | `ksks-design` |
```
