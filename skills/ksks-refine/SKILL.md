---
name: ksks-refine
description: Refine individual technical modules in research/method-tree.md via targeted literature/code survey and candidate trade-off discussion. Use when deciding concrete algorithms, losses, or architectures for method modules. Do not use for code debugging.
license: MIT
metadata:
  suite: kasukasu-research
  stage: refine
  version: "1.0"
---

# `ksks-refine` — Iterative Module & Algorithm Refinement

Drill down into individual undecided (`Draft` or `Needs-Revision`) modules in `research/method-tree.md` through targeted paper/reference-code comparisons, candidate trade-off discussions, and interface consistency checks.

## Zero-Error Startup, Scripts & File Boundaries

- **Do NOT read `references/*.md` on startup**: Essential rules and the canonical `M-*` node schema are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/method-tree-schema.md`](references/method-tree-schema.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- Bundled linter (run silently in Step 5 after updating `research/method-tree.md`): [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py).
- **Zero-Error Workspace Discovery**: Check the project root first, then verify `research/method-tree.md` exists before calling `read_file`.
- **Write Scope**: After explicit user confirmation, update only `research/method-tree.md`, `research/literature/index.md` (+ optional `notes/`), `research/knowledge/insights.md` (marking consumed `Open` takeaways `Applied` or `Dismissed`), and `research/status.md`. Never mutate `research-goal.md`, `review.md`, `experiments/`, or project code; never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Plain Human & Academic Prose — Zero Jargon Piles**:
   - Converse in the **researcher's active language**.
   - Keep `L0`–`L4`, `Stage C`, `STOP & CONFIRM`, `Graveyard`, and `[Literature-Fact]` **inside saved files only**, and never use workflow/internet buzzwords (*"推进 L3 节点收敛"*, *"对齐颗粒度"*, *"增量落盘"*). Explain trade-offs in clear, direct words rather than stacking unexplained buzzwords.
2. **Silent Bookkeeping**:
   - Do **NOT** narrate background housekeeping (*"已将 P005–P006 入库 literature/index.md"*, *"已通过 ksks_tree_lint.py 校验"*, *"已更新 status.md"*). Keep replies tight and centered on mathematical/empirical trade-offs and the single module choice.

---

## Execution Workflow (One Module per Turn)

### Step 1 — Silent Workspace Check & Target Module Selection
1. Check workspace root -> `research/`:
   - If `research/method-tree.md` does not exist yet, answer the user's immediate technical question directly and mention in one sentence that they can use `ksks-explore` / `ksks-design` to set up the overall method framework first.
2. Silently read `research/method-tree.md` (including `## Dead-Ends & Rejected Decisions (Graveyard)`), plus `research/knowledge/index.md` and `research/knowledge/insights.md` if present (opening any `K-NNN`/`Pxxx` study notes tied to the target module before running redundant web searches, and surfacing relevant `Open` takeaways from `insights.md` so confirmed study findings flow into the module choice and get marked `Applied`).
3. If the user did not specify which module to refine, identify remaining undecided (`Draft` / `Needs-Revision`) modules ordered upstream-to-downstream and focus on the single most important one. Briefly restate what that module needs to accomplish and how it connects to neighboring modules.

### Step 2 — Targeted Literature & Reference Code Survey (2–3 Queries Max)
1. Verify any paper or codebase the user mentioned first, then run **at most 2–3 focused searches** for concrete formulations, reference tricks, and failure modes relevant to this module (never fabricate citations; mark any offline memory-only recall honestly; skip options already ruled out in `Graveyard` or `[Rejected]`/`[Superseded]`).
2. Silently prepare any newly verified `Pxxx` entries for `research/literature/index.md`.

### Step 3 — Compare 2–4 Concrete Candidates Naturally
Present **2–4 distinct candidates** for the active module:
- Core mathematical intuition and input/output interface;
- What verified papers or derivations show about its strengths and failure regimes;
- Compute/memory overhead relative to the project's hardware constraints.
*(Never recommend locking a primary choice backed solely by unverified memory.)*

### Step 4 — Wait for the Researcher's Choice
Ask the researcher how they want to proceed on this module before editing `research/method-tree.md`:
1. **Pick a primary design** (locking it as `[Selected]`, keeping viable fallbacks as `[Candidate]` with clear switch triggers, and recording why discarded options were `[Rejected]`);
2. **Leave 2+ candidates open for an empirical head-to-head test** (`Status: Deferred-To-Exp` on disk, agreeing on a concrete metric and decision threshold);
3. **Explore a custom/hybrid idea**; or
4. **Leave it open for now** and move to another module.

*(If replacing an earlier `[Selected]` design, move the old one to `[Superseded]` on disk with its exact failure/rejection reason, and add a `Graveyard` `D-NNN` row if the lesson spans multiple modules.)*

### Step 5 — Silent Interface Check, Lint & Next Step
1. Check connected modules in `#### Cross-Dependencies` (keeping `M-*` IDs fixed permanently); add new `Draft` sub-nodes or flag affected neighbors `Needs-Revision` if interfaces changed.
2. Increment `method_version` (`last_updated_by: ksks-refine`) and silently save `research/method-tree.md`, `research/literature/index.md`, and `research/status.md` (<= 50 lines).
3. Silently run `ksks_tree_lint.py` (`python3` on Linux/macOS, `python` on Windows; or manual 8-point schema check if sandboxed) and fix any formatting defects.
4. Naturally move to the next undecided module, or once core modules are settled, suggest running `ksks-review` (ideally in a fresh session or second agent) for an independent audit before coding experiments.

---

## Canonical On-Disk Node Block Schema (Exact ASCII Markers)

```markdown
### M-2.1 <Module Title>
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
- N/A (Write concrete metric & threshold when `Status: Deferred-To-Exp`)

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-1`
```
