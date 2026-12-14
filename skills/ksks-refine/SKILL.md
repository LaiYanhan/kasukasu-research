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

## Zero-Error Startup, Scripts & Optional References

- **Do NOT read `references/*.md` on startup**: Core protocol rules and the canonical `M-*` node block schema are inlined below so Turn 1 runs without extra reference reads.
- Bundled linter (run in Step 5 after updating `research/method-tree.md`):
  - [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py)
- Optional deep references (consult ONLY for edge-case lookups; if blocked by an agent sandbox or symlink rule, continue immediately using the inlined contract below without retrying):
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/method-tree-schema.md`](references/method-tree-schema.md)
- **Zero-Error Workspace Discovery**: List the project root first; check whether `research/` and `research/method-tree.md` exist before calling `read_file`.

---

## Core Governance & Role-Based Access Control (RBAC)

- **Language Mirroring**: Converse and write technical prose in the **researcher's active language**. Keep YAML frontmatter keys, `### M-<id>` headings, `- **Layer**:` (`L0`–`L4`), `- **Status**:` (`Draft`|`Confirmed`|`Deferred-To-Exp`|`Needs-Revision`|`Deprecated`), `- **Selected**:`, candidate tags (`[Proposed]`|`[Selected]`|`[Candidate]`|`[Rejected]`|`[Superseded]`), and evidence tags in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **RBAC**:
  - **Reads** (if present): `research/method-tree.md`, `research/research-goal.md`, `research/literature/index.md` (+ `notes/`, `papers/`), `research/status.md`.
  - **Writes** (only after explicit user confirmation): `research/method-tree.md`, `research/literature/index.md` (+ `notes/`), `research/status.md`.
  - **Forbidden**: Never mutate `research/research-goal.md` (`L0` escalates to `ksks-explore`), `research/review.md`, `experiments/`, or project code; never read `research/reviews/archive/*` unless asked.

---

## Execution Workflow (Per-Node 5-Step Micro-Loop)

### Step 1 — Non-Failing Workspace Check & Target Node Selection
1. Inspect workspace root -> `research/`:
   - **Graceful Stage-Mismatch Fast-Path**: If `research/method-tree.md` does not exist yet, do NOT fail with errors — answer the user's immediate algorithmic question concisely, and add a one-line recommendation to initialize the project goal via `ksks-explore` or the `L1`/`L2` backbone via `ksks-design` before refining sub-nodes.
2. Read `research/method-tree.md` (including `## Dead-Ends & Rejected Decisions (Graveyard)`).
3. If the user did not name a specific `M-ID`, list remaining `Draft` and `Needs-Revision` nodes ordered by dependency priority (`L2` before `L3`, upstream before downstream) and focus on the single highest-priority `M-ID`.
4. Restate `M-ID`, `Layer`, `Goal`, `Decision Boundaries`, and `Cross-Dependencies`. (If impact spans higher layers, propose promoting `Layer` while **keeping `M-ID` permanently unchanged**.)

**Completion Criterion**: Single target `M-ID` (or tightly coupled pair) active with clear boundaries.

### Step 2 — Targeted Literature & Reference Code Survey (2–3 Queries Max)
1. Anchor on any user-suggested paper/repo first and run **at most 2–3 focused searches** for concrete formulations, loss properties, and failure modes matching `M-ID`:
   - *Tier 1*: Connected scholarly MCP tools or `research/literature/papers/`.
   - *Tier 2*: Built-in web search/fetch on official papers and reference implementations.
   - *Tier 3 (Offline Guardrail)*: Declare offline status, ask for local PDFs/snippets if needed, tag memory leads `[UNVERIFIED]` + `Unverified-Memory`, and never fabricate citations or equations.
2. Filter out mechanisms ruled out by `Graveyard` `D-NNN` rows or existing `[Rejected]`/`[Superseded]` conditions.

**Completion Criterion**: 2–4 candidate mechanisms grounded in verified papers (`Pxxx`) or explicit mathematical derivations.

### Step 3 — Present 2–4 Concrete Candidates with Trade-Offs
For the active `M-ID`, contrast **2–4 candidates** clearly:
- Mathematical formulation and exact input/output tensor or structural contract.
- Four-way evidence tags (`[Literature-Fact]` with `Pxxx` + tier, `[Theoretical-Derivation]`, `[Research-Hypothesis]`).
- Pros, failure regimes, and compute/memory cost vs. `research-goal.md` constraints.
- Note that `[Selected]` choices cannot rely solely on `Unverified-Memory` citations.

**Completion Criterion**: Focused trade-off comparison presented for one node decision.

### Step 4 — `STOP & CONFIRM` Decision Gate
> **STOP & CONFIRM**: Ask the researcher to pick one action for `M-ID` before writing `research/method-tree.md`:
> 1. **Confirm `[Selected]`**: Lock one choice (`Status: Confirmed`, `- **Selected**: <Name>`), retain viable backups as `[Candidate]` (`Activation Condition`), and mark ruled-out options `[Rejected]` (`Rejection Condition`).
> 2. **Defer to Experiment (`Status: Deferred-To-Exp`)**: Retain 2+ `[Candidate]` options (`Selected: None`) and specify an exact quantitative metric and threshold in `#### Deferred Experimental Criteria`.
> 3. **Custom / Hybrid Option**: Derive or verify a user-proposed alternative.
> 4. **Skip for Now**: Leave `Status: Draft` and move to another node.

*(If replacing an earlier `[Selected]` candidate, mark the old one `[Superseded]` with its exact rejection/failure condition, and append a `Graveyard` `D-NNN` row if the lesson is cross-module.)*

**Completion Criterion**: Explicit user decision received for `M-ID`.

### Step 5 — Cross-Dependency Audit, Deterministic Lint & Routing
1. Audit all `M-*` neighbors in `#### Cross-Dependencies`; spawn `Draft` child nodes (`M-<id>.1`) or mark affected neighbors `Needs-Revision` if interfaces shifted.
2. Update `research/literature/index.md` (`ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path`), increment `method_version`, set `last_updated_by: ksks-refine`, and save `research/method-tree.md`.
3. Run the bundled linter:
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
   - **Manual Fallback**: Verify unique `M-*` IDs, valid `Layer`/`Status`, matching `- **Selected**:` and single `[Selected]` tag on `Confirmed` nodes, non-`N/A` criteria on `Deferred-To-Exp` nodes, valid `Cross-Dependencies`, and verified citations.
4. Update `research/status.md` (<= 50 lines). Offer the next `Draft` node in `ksks-refine`, or recommend `ksks-review` once core `L1`–`L3` nodes are settled.

---

## Inlined Canonical Node Block Reminder

```markdown
### M-2.1 <Node Title>
- **Layer**: L2
- **Status**: Confirmed
- **Selected**: <Exact Candidate Name>
- **Goal**: <One-sentence objective>

#### Candidates
- **<Exact Candidate Name>** [Selected]
  - Pros: ...
  - Risks: ...
  - Evidence: P003 (`Verified-FullText`)
  - Rationale: ...
- **<Backup Name>** [Candidate]
  - Pros: ...
  - Risks: ...
  - Activation Condition: ...

#### Decision Boundaries
- **Responsibility**: ...
- **Method Boundary**: ...
- **Dependency Boundary**: ...

#### Deferred Experimental Criteria
- N/A (Required non-empty metric & threshold when `Status: Deferred-To-Exp`)

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-1`
```
