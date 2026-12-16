---
name: ksks-design
description: Design the high-level methodology backbone and initialize research/method-tree.md with clear module boundaries and dataflow. Use after the research goal in research-goal.md is confirmed. Do not use for fine-grained hyperparameters or implementation code.
license: MIT
metadata:
  suite: kasukasu-research
  stage: design
  version: "1.0"
---

# `ksks-design` — Method Framework & Module Breakdown

Translate a confirmed research goal (`research/research-goal.md`) into a coherent overall method framework and clean module decomposition, initializing `research/method-tree.md` (`v0.1`) with explicit interfaces, backup candidates, and decision boundaries.

## Zero-Error Startup, Scripts & File Boundaries

- **Do NOT read `references/*.md` on startup**: All essential rules and the exact `research/method-tree.md` parser schema are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/method-tree-schema.md`](references/method-tree-schema.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- Bundled linter (run silently in Step 4 after writing `research/method-tree.md`): [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py).
- **Zero-Error Workspace Discovery**: Check the project root directory first before reading anything under `research/` — never call `read_file` or `ls` on `research/...` when `research/` does not exist yet.
- **Write Scope**: After explicit user confirmation, write only `research/method-tree.md`, `research/literature/index.md` (if new papers were verified), `research/knowledge/insights.md` (marking consumed `Open` takeaways `Applied` or `Dismissed`), and `research/status.md`. Never silently alter `research-goal.md`, write `review.md`, touch `experiments/` or code, or read `research/reviews/archive/*`.

---

## Communication Style (Read Carefully!)

1. **Plain Human & Academic Language — Zero Jargon Piles**:
   - Converse in the **researcher's active language**.
   - Keep `L0`–`L4`, `Stage B`, `STOP & CONFIRM`, `Gate 1/2`, `Graveyard`, and `[Literature-Fact]` **strictly inside saved files on disk**, and never use internet/workflow buzzwords (*"增量落盘"*, *"对齐颗粒度"*, *"收敛 L1 主干"*, *"心智模型"*). Explain architectural mechanisms in clear, direct words rather than stacking dense buzzwords.
2. **Silent Bookkeeping (Never Report Clerical Steps)**:
   - Do **NOT** announce *"已将 P001–P004 入库 literature/index.md"*, *"已运行 ksks_tree_lint.py 零错误通过"*, or *"已同步更新 status.md"*. Do all indexing, linting, and dashboard updates silently in the background; report lint findings only if a check fails and needs user input.

---

## Execution Workflow

### Step 1 — Silent Pre-Flight Check & Smooth Early-Idea Fast-Path
Check the project root directory first:
- **If `research/research-goal.md` exists and is confirmed**: Silently read `research-goal.md` (paying explicit attention to `## 5. Open Questions`), `literature/index.md` (if present), `knowledge/index.md` & `knowledge/insights.md` (if present — opening relevant `K-NNN`/`Pxxx` study notes and surfacing any `Open` takeaways in `insights.md` so what the user learned directly informs framework choices, marking consumed takeaways `Applied` once saved), and `method-tree.md` (if present, checking ruled-out ideas at the bottom so dead-ends are never re-proposed), then proceed to **Step 2**. (If `research/discussion.md` still has `status: Open` on an unconfirmed `Draft` goal, mention in one plain sentence that there is still an unfinished direction debate in `research/discussion.md` they may want to wrap up in `ksks-explore` first.)
- **If `research/` does not exist yet OR the user brings a raw, vague inspiration asking for preliminary survey / clarifying questions**:
  - Do **NOT** stall or lecture about missing files. Help immediately in this turn:
    1. Verify any seed paper/method the user mentioned first, and run **at most 2–3 focused literature searches** (never fabricate citations; mark any unverified offline recall honestly).
    2. Outline 2–3 concrete problem angles showing how existing work operates and where the open gap sits.
    3. Ask **one** focused question to sharpen the problem scope and practical constraints.
    4. Mention casually in one plain sentence at the end that while the research question itself is still taking shape, they can use `ksks-explore` for the next turns to settle the problem definition before finalizing the method architecture.

### Step 2 — Propose & Agree on the Overall Method Framework
1. Propose **2–3 distinct, literature-grounded method frameworks** capable of solving the target bottleneck within the project's compute and data constraints (cap new verification searches at 2–3 focused queries; never base a recommended option solely on unverified memory).
2. For each option, explain naturally:
   - Core algorithmic/mathematical mechanism and where the novelty sits relative to prior papers;
   - Expected strengths, primary failure modes, and compute cost.
3. Ask the researcher to pick one direction (or blend/propose an alternative) — **one focused decision turn** — and wait for their explicit confirmation before locking the framework. Retain strong runner-up ideas as backup `[Candidate]` entries and ruled-out ideas as `[Rejected]` or bottom `Graveyard` entries on disk.

### Step 3 — Break Down Modules, Dataflow & Interfaces
1. Decompose the chosen framework into clean functional modules and training/inference stages:
   - Trace end-to-end inputs, intermediate representations/structures, training objectives, and execution order across modules.
   - Assign permanent `M-*` IDs (`M-1`, `M-2`, `M-2.1`, ...) on disk (IDs stay fixed permanently even if a module's internal `Layer` tag changes later).
   - Leave fine-grained component choices (specific losses, sub-architectures, hyperparameters) as undecided `Draft` child nodes for `ksks-refine` rather than locking unvetted details prematurely.
2. Present the module breakdown and inter-module interfaces cleanly in plain academic prose, and wait for the researcher's confirmation before writing `Confirmed` modules to disk.

### Step 4 — Write `research/method-tree.md`, Silently Lint & Route
1. Write `research/method-tree.md` (`method_version: v0.1`, or incremented version) strictly matching the canonical on-disk schema below, and silently update `research/literature/index.md` and `research/status.md` (<= 50 lines).
2. Silently run the deterministic linter and fix any schema mistakes before replying:
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Manual Fallback**: Verify unique `M-*` IDs, valid `Layer` (`L0`–`L4`) and `Status` (`Draft`|`Confirmed`|`Deferred-To-Exp`|`Needs-Revision`|`Deprecated`), matching `- **Selected**:` and single `[Selected]` candidate on `Confirmed` nodes, existing `Cross-Dependencies` targets, and verified citations.
3. Let the user know `research/method-tree.md` is ready and suggest `ksks-refine` next to work through the undecided sub-modules one by one.

---

## Canonical On-Disk `research/method-tree.md` Schema (Exact ASCII Markers)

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

### M-1 <Core Framework Title>
- **Layer**: L1
- **Status**: Confirmed
- **Selected**: <Exact Selected Candidate Name>
- **Goal**: <One-sentence objective>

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
- **Method Boundary**: <What this locks vs. leaves open>
- **Dependency Boundary**: <Interface contract with linked M-* nodes>

#### Deferred Experimental Criteria
- N/A

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-2.1`

### M-2.1 <Undecided Sub-Module Title>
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
