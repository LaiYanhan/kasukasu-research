<!-- GENERATED FROM shared/references/method-tree-schema.md — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py -->

# Canonical Method Tree & Graveyard Schema (`research/method-tree.md`)

Single Source of Truth for the structure, finite state machines, and deterministic parser contract of `research/method-tree.md`. Both `ksks_tree_lint.py` and `ksks_method_diff.py` parse the exact ASCII markers defined below. Prose explanations may use the researcher's active language.

---

## 1. Frontmatter Contract

`research/method-tree.md` MUST start at line 1 with a YAML frontmatter block delimited by `---`:

```yaml
---
method_version: v0.3
last_updated: 2026-12-14
last_updated_by: ksks-refine
goal_ref: research/research-goal.md
---
```

Required keys:
- `method_version`: Version token (`v0.1`, `v0.2`, `v1.0`, ...). Increment whenever nodes, candidates, or Graveyard entries change.
- `last_updated`: ISO date `YYYY-MM-DD`.
- `last_updated_by`: Name of the `ksks-*` skill performing the update (`ksks-design`, `ksks-refine`, `ksks-revise`, or `ksks-exp-analyze`).
- `goal_ref`: Relative POSIX path to `research/research-goal.md`.

Optional sections before node blocks:
- `# Method Tree: <Short Project Title>`
- `## Backbone Overview & Dataflow` (concise ASCII diagram or numbered stage pipeline describing end-to-end training and inference flow across `M-*` nodes).

---

## 2. Decision Impact Layers (`L0`–`L4`) & Immutable Node IDs

- **Permanent ID Decoupling**: Node IDs match `^M-[0-9]+(\.[0-9]+)*$` (e.g., `M-1`, `M-2`, `M-2.1`, `M-3.2.1`). Node IDs are **permanently decoupled from `Layer`**. Promoting a node from `L3` to `L1` or demoting `L2` to `L3` updates `- **Layer**:` in place and MUST NEVER rename its `M-*` identifier.
- **Impact-Based Layer Assignment**: Assign `Layer` by actual methodological blast radius in the current study rather than generic ML labels:

| Layer | Decision Scope | Required Approval Gate |
| :--- | :--- | :--- |
| `L0` | Research goal, core problem statement, scope & non-goals (owned by `research/research-goal.md`) | Explicit user re-scoping via `ksks-explore` |
| `L1` | Core research mechanism, primary theoretical formulation, overall framework | Dedicated comparative discussion + explicit `STOP & CONFIRM` |
| `L2` | Module decomposition, training stages, objective coupling, inter-module interfaces | Explicit `STOP & CONFIRM` + cross-dependency audit |
| `L3` | Module-internal algorithms, loss terms, architectures, sampling or regularization schemes | Node trade-off discussion + explicit `STOP & CONFIRM` before `[Selected]` |
| `L4` | Hyperparameters, scalar weights, widths/depths, learning-rate schedules, thresholds | User confirmation or within a user pre-authorized sweep range |

---

## 3. Finite State Machines

### 3.1 Node `Status` Values (Exact Case-Sensitive ASCII)
- `Draft`: Node created; candidates not yet converged. `- **Selected**: None` (or omitted/TBD).
- `Confirmed`: User confirmed a concrete design choice. Exactly one candidate MUST carry `[Selected]`, and its name MUST match `- **Selected**: <Candidate Name>`.
- `Deferred-To-Exp`: Multiple plausible `[Candidate]` options retained intentionally for empirical comparison. `#### Deferred Experimental Criteria` MUST specify concrete metrics and decision thresholds (cannot be `N/A` or empty).
- `Needs-Revision`: Previously confirmed or drafted node reopened due to review issue `R-NNN`, cross-dependency shift, or empirical `Method-Limitation`.
- `Deprecated`: Node retired from the active architecture (keep the block or move rationale to Graveyard so historical `exp-NNN` references remain traceable; `[Selected]` must not remain active).

### 3.2 Candidate Tags (Exact Case-Sensitive ASCII)
Each top-level bullet under `#### Candidates` MUST follow `- **<Candidate Name>** [<Tag>]`:
- `[Proposed]`: Newly surfaced option under active discussion; not yet approved or rejected.
- `[Selected]`: Active confirmed choice for this node (at most one per node; mandatory when `Status: Confirmed`). Requires `Evidence` (citing `Pxxx` with Verification Tier, mathematical derivation, or `exp-NNN`; NEVER solely `Unverified-Memory`) and `Rationale`.
- `[Candidate]`: Viable backup retained for fallback or ablation. Include `Pros`, `Risks`, and `Activation Condition` (when to switch to it).
- `[Rejected]`: Ruled out before selection. Requires `Rejection Condition` stating why it fails or violates constraints.
- `[Superseded]`: Previously `[Selected]` in an earlier `method_version`, later replaced due to theoretical flaw (`R-NNN`) or empirical limitation (`exp-NNN`). Requires `Rejection Condition` / failure regime so future sessions never retry it blindly.

---

## 4. Canonical Node Block Template

Every node MUST begin with `### M-<id> <Node Title>` and preserve these exact ASCII field labels and `####` subsection headings:

```markdown
### M-2.1 Temporal Trajectory Encoder
- **Layer**: L2
- **Status**: Confirmed
- **Selected**: GRU
- **Goal**: Encode variable-length state-action prefixes into a fixed-dimensional latent representation `z_t`.

#### Candidates
- **GRU** [Selected]
  - Pros: Parameter-efficient recurrent inductive bias; stable optimization on medium-sized offline datasets.
  - Risks: Potential gradient decay over sequences exceeding 200 steps.
  - Evidence: P003 (`Verified-FullText`), P008 (`Verified-Abstract`)
  - Rationale: Matches sample-size constraint while satisfying streaming state updates required by `M-2.2`.
- **Causal Transformer** [Candidate]
  - Pros: Parallel context aggregation and long-horizon credit assignment.
  - Risks: Overfits under <50k trajectories without heavy dropout/warmup tuning.
  - Activation Condition: Activate if `exp-001` diagnostics show representation collapse on trajectories longer than 150 steps.
- **Temporal CNN** [Rejected]
  - Rejection Condition: Fixed receptive field conflicts with irregular variable-step sampling intervals defined in `research-goal.md`.

#### Decision Boundaries
- **Responsibility**: Map prefix `(s_1, a_1, ..., s_t, a_t)` to latent vector `z_t in R^d`.
- **Method Boundary**: Locks recurrent gating family; hidden dimension `d` and layer count belong to `L4`.
- **Dependency Boundary**: Output shape and normalization contract consumed directly by `M-2.2`.

#### Deferred Experimental Criteria
- N/A

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-2.2`
- `M-3.1`
```

Parser invariants for `#### Cross-Dependencies`:
- List dependent node IDs as backticked or plain `M-<id>` tokens (e.g., ``- `M-2.2` ``) or `- None` if isolated. Every referenced `M-<id>` MUST exist as a `### M-<id>` heading in the same `method-tree.md`.

---

## 5. Dead-Ends & Rejected Decisions (Graveyard)

`research/method-tree.md` MUST include the following section at the bottom of the file (after all `### M-*` blocks):

```markdown
## Dead-Ends & Rejected Decisions (Graveyard)

| ID | Rejected Idea / Mechanism | Failure / Rejection Condition | Re-open Trigger | Source |
| :--- | :--- | :--- | :--- | :--- |
| D-001 | End-to-end discrete rule selection inside policy gradient | Non-differentiable branching caused high-variance zero-signal updates on small offline batches | Reconsider only if dataset scales >10x or a low-variance control variate is proven | `review-001` / `R-002` |
```

If no global dead-ends exist yet (e.g., initial `v0.1` design), keep the heading and table header intact (or a placeholder row noting none recorded yet) so downstream skills know where to append `D-001`, `D-002`, etc.

---

## 6. Manual Linting Checklist (Sandbox Fallback)

When `ksks_tree_lint.py` cannot be executed, manually verify all 8 checks before finishing a turn:
1. Valid YAML frontmatter at top with `method_version`, `last_updated`, `last_updated_by`, `goal_ref`.
2. Every `### M-*` ID is unique and matches `^M-[0-9]+(\.[0-9]+)*$`.
3. `- **Layer**:` is one of `L0`, `L1`, `L2`, `L3`, `L4`.
4. `- **Status**:` is one of `Draft`, `Confirmed`, `Deferred-To-Exp`, `Needs-Revision`, `Deprecated`.
5. Every `Confirmed` node has exactly one `[Selected]` candidate under `#### Candidates` whose name matches `- **Selected**:`, and non-`Confirmed` (`Deprecated`/`Draft`) nodes do not leave stale `[Selected]` tags active when `Selected: None`.
6. Every `Deferred-To-Exp` node has non-empty, non-`N/A` criteria under `#### Deferred Experimental Criteria`.
7. Every `M-*` listed under `#### Cross-Dependencies` resolves to an existing `### M-*` node in the document.
8. No `[Selected]` candidate relies solely on `Unverified-Memory` / `[UNVERIFIED]` citations when cross-checked against `research/literature/index.md`, and `## Dead-Ends & Rejected Decisions (Graveyard)` is present at the end of the file.
