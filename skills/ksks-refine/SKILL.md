---
name: ksks-refine
description: Refine individual technical nodes (L2/L3/L4) in research/method-tree.md via targeted literature/code survey and candidate trade-off discussion. Use when deciding algorithms, losses, or architectures for method nodes. Do not use for code debugging.
license: MIT
metadata:
  suite: kasukasu-research
  stage: refine
  version: "1.0"
---

# `ksks-refine` — Stage C: Iterative Node Refinement

Drill down into individual `Draft` or `Needs-Revision` nodes (`L2`, `L3`, or critical `L4`) in `research/method-tree.md` via targeted literature/reference-code survey, candidate comparison, and cross-dependency auditing.

## Bundled References & Scripts

- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, 3-tier literature verification, 4-way evidence labels, and progressive grilling.
- [`references/method-tree-schema.md`](references/method-tree-schema.md) — Canonical `M-*` node block structure, candidate FSM tags, `Deferred-To-Exp` criteria, and Graveyard contract.
- [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) — Deterministic Method Tree structural and citation linter.

---

## Language Mirroring & File Hygiene

- Converse and write technical analyses in the **researcher's active language**.
- Keep all YAML frontmatter keys, `### M-<id>` headers, `- **Layer**:`, `- **Status**:`, `- **Selected**:`, candidate tags (`[Proposed]`, `[Selected]`, `[Candidate]`, `[Rejected]`, `[Superseded]`), and evidence tags in **canonical ASCII**.
- Save all files in **UTF-8 without BOM**, **LF (`\n`)**, with **POSIX (`/`)** paths.

---

## Role-Based Access Control (RBAC)

- **Reads**: `research/method-tree.md`, `research/research-goal.md`, `research/literature/index.md` (+ `notes/` and `papers/`), `research/status.md`.
- **Writes** (only after explicit user confirmation):
  - `research/method-tree.md`
  - `research/literature/index.md` and `research/literature/notes/Pxxx-<slug>.md`
  - `research/status.md`
- **Forbidden**:
  - Do NOT mutate `research/research-goal.md` (`L0` changes must escalate to `ksks-explore`).
  - Do NOT modify `research/review.md`, `experiments/`, or project implementation code.
  - Do NOT read `research/reviews/archive/` unless explicitly requested by the user.

---

## Execution Workflow (Per-Node 5-Step Micro-Loop)

### Step 1 — Select Target Node & Restate Boundaries
1. Read `research/method-tree.md`, including `## Dead-Ends & Rejected Decisions (Graveyard)`.
2. If the user did not name a specific `M-ID`, list all remaining `Draft` and `Needs-Revision` nodes ordered by dependency priority (`L2` before `L3`, upstream before downstream) and recommend the single highest-priority node to refine first.
3. Restate the target node's `M-ID`, `Layer`, `Goal`, `Decision Boundaries` (`Responsibility`, `Method Boundary`, `Dependency Boundary`), and `Cross-Dependencies` (`M-*` neighbors).
   - If the node's true impact turns out broader than its current `Layer` (e.g., an `L3` loss choice changes `L1`/`L2` training stages), flag the layer promotion explicitly while **keeping its `M-*` ID unchanged**.

**Completion Criterion**: Single target `M-ID` (or tightly coupled pair) active with clear upstream/downstream contracts.

### Step 2 — Targeted Literature & Reference Implementation Survey
1. Search for concrete algorithmic designs, mathematical formulations, and known failure modes addressing the target node's `Goal` and constraints using the 3-tier hierarchy (`references/research-protocol.md`):
   - **Tier 1**: Connected scholarly MCP tools or local files in `research/literature/papers/`.
   - **Tier 2**: Built-in web search/fetch on official papers and reference codebases.
   - **Tier 3 (Offline Guardrail)**: Declare offline status openly, ask for local PDFs/abstracts/snippets if needed, tag memory leads `[UNVERIFIED]` / `Unverified-Memory`, and never fabricate citations or equations.
2. Append verified sources (`Pxxx`) to `research/literature/index.md` and write deep reading notes in `research/literature/notes/` only for pivotal papers whose equations or tricks directly shape this node.
3. Filter out any approach that violates `Graveyard` `D-NNN` entries or the node's existing `[Rejected]` / `[Superseded]` conditions.

**Completion Criterion**: Candidate pool grounded in verified sources (`Verified-FullText` / `Verified-Abstract`) or explicit mathematical derivations.

### Step 3 — Present 2–4 Concrete Candidates with Trade-Offs
Present **2–4 distinct candidates** for the active `M-ID`:
- Mathematical intuition and exact input/output contract.
- Evidence classification (`[Literature-Fact]` citing `Pxxx` + tier, `[Theoretical-Derivation]`, or `[Research-Hypothesis]`).
- Pros, failure regimes / risks, and compute/memory overhead relative to `research-goal.md` constraints.
- Remind the user that no `[Selected]` decision can rely solely on `Unverified-Memory` citations.

**Completion Criterion**: Structured trade-off comparison delivered for one focused node decision.

### Step 4 — `STOP & CONFIRM` Decision Gate
> **STOP & CONFIRM**: Ask the researcher to choose one of four explicit actions for `M-ID` before editing `research/method-tree.md`:
> 1. **Confirm `[Selected]`**: Lock one candidate (`Status: Confirmed`), retain viable backups as `[Candidate]` (with `Activation Condition`), and mark ruled-out options `[Rejected]` (with `Rejection Condition`).
> 2. **Defer to Experiment (`Status: Deferred-To-Exp`)**: Retain 2+ `[Candidate]` options and agree on an exact quantitative metric and decision threshold under `#### Deferred Experimental Criteria`.
> 3. **Propose Custom / Hybrid Option**: Explore or derive a third user-suggested mechanism.
> 4. **Skip for Now**: Leave `Status: Draft` and move to another `M-ID`.

If replacing a previously `[Selected]` option, transition the old option to `[Superseded]` with its exact rejection/failure condition (and add a `Graveyard` `D-NNN` entry if the lesson spans multiple modules).

**Completion Criterion**: Explicit user decision received for the active `M-ID`.

### Step 5 — Audit Cross-Dependencies, Lint & Route
1. Check every neighbor listed in `#### Cross-Dependencies` (and any node pointing to `M-ID`):
   - If the newly confirmed choice alters tensor contracts, normalization assumptions, or child `L3`/`L4` requirements, spawn new `Draft` child nodes (`M-<id>.1`, ...) or mark affected neighbors `Needs-Revision` and alert the user.
2. Increment `method_version`, set `last_updated` and `last_updated_by: ksks-refine`, and write `research/method-tree.md`.
3. Run the bundled deterministic linter:
   - **Linux / macOS**:
     ```bash
     python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Windows**:
     ```powershell
     python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md
     ```
   - **Manual Sandbox Fallback**: If shell execution is blocked, run the 8-point checklist in `references/method-tree-schema.md` manually.
4. Update `research/status.md` (<= 50 lines).
   - If critical `L2`/`L3` nodes remain in `Draft`, offer to continue the next node in `ksks-refine`.
   - Once all `L1`–`L3` nodes needed for an initial testable system are `Confirmed` or `Deferred-To-Exp`, recommend running `ksks-review` (ideally in a fresh session) before starting experiments.
