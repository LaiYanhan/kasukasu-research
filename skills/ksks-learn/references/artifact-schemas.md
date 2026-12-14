<!-- GENERATED FROM shared/references/artifact-schemas.md — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py -->

# Canonical Research & Experiment Artifact Schemas

Templates and structural contracts for persistent workspace files outside `research/method-tree.md`. Keep all YAML keys, section headings, ID tokens, and status enums in exact ASCII; write prose in the user's active language; save in UTF-8 LF with POSIX `/` paths.

---

## 1. Session Dashboard (`research/status.md`, <= 50 Lines)

Updated at the end of every write-capable skill turn so any fresh session or agent immediately sees project state without loading cold files.

```markdown
# Research Status Dashboard

- **Last Updated**: 2026-12-14 (`ksks-refine`)
- **Current Stage**: Stage C — Node Refinement
- **Goal Status**: Confirmed (`research/research-goal.md`)
- **Method Version**: `v0.3` (`research/method-tree.md`)
- **Node Summary**: 4 Confirmed, 1 Deferred-To-Exp, 2 Draft, 0 Needs-Revision
- **Active Review**: Round 1 (`0` Open, `3` Resolved in `research/review.md`)
- **Latest Experiment**: `exp-001` (`completed` — see `experiments/exp-001/analysis.md`)
- **Learning Queue**: `1` Open, `0` In-Progress, `2` Closed (`research/learning/index.md`)
- **Active Blockers**:
  - `M-3.2` loss weighting still in `Draft`.
- **Recommended Next Skill**: `ksks-refine` (finish `M-3.2`) or `ksks-review` (full theoretical audit).
```

---

## 2. Research Goal (`research/research-goal.md`)

Contains **six fixed sections**. Section 1 is strictly **append-only** — never overwrite or paraphrase away the user's raw initial idea.

```markdown
---
status: Draft | Confirmed
last_updated: 2026-12-14
last_updated_by: ksks-explore
---

# Research Goal

## 1. Original Idea (Append-Only)
- [2026-12-14] <Exact verbatim user prompt or initial raw research idea>

## 2. Confirmed Research Goal (L0)
- **Problem Statement**: ...
- **Target Gap in Literature**: ...
- **Core Research Question**: ...
- **Success Definition**: ...

## 3. Scope & Explicit Non-Goals
- **In Scope**: ...
- **Explicit Non-Goals**: ...

## 4. Constraints
- **Compute & Hardware**: ...
- **Data / Environment**: ...
- **Target Benchmarks / Baselines**: ...

## 5. Open Questions
- ...

## 6. Goal Evolution Log
- `2026-12-14` (`ksks-explore`): Initial L0 goal scoped and confirmed with user.
```

### 2.1 Cross-Model Direction Discussion (`research/discussion.md`)

Created and updated by `ksks-explore` when a second model critiques `research/research-goal.md` and debates interactively with the researcher (leaving `research-goal.md` untouched until the primary model and researcher adjudicate the open points).

```markdown
---
target: research/research-goal.md
status: Open | Resolved
last_updated: 2026-12-14
---

# Cross-Model Direction Discussion

## 1. Clarified & Defended Points
- **<Topic>**: <Critique raised -> User's defense/clarification -> Settled boundary>

## 2. Contested Points (Unresolved Disagreements)
- **<Topic>**:
  - Critique: ...
  - User Defense: ...
  - Remaining Gap: ...

## 3. Open Hard Questions
- **<Topic>**: <Shared bottleneck to resolve in research-goal.md or carry into ksks-design>
```

---

## 3. Literature Index & Reading Notes (`research/literature/`)

### 3.1 `research/literature/index.md`

```markdown
# Literature Index

| ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P001 | 2023 | Decision Transformer Survey / Paper Title | https://arxiv.org/abs/xxxx.xxxxx | `Verified-FullText` | Shows return-conditioned policies degrade under stochastic transitions | `L0`, `M-1` | `research/literature/papers/P001.pdf` |
| P002 | 2024 | Example Memory Lead [UNVERIFIED] | `Unverified` | `Unverified-Memory` | [UNVERIFIED] Possible contrastive world-model baseline to verify | `M-2.1` | `-` |
```

**Verification Tier Enum**:
- `Verified-FullText`
- `Verified-Abstract`
- `Verified-Metadata`
- `Unverified-Memory` (MUST include `[UNVERIFIED]` marker; forbidden as sole evidence for `[Selected]` choices or `Blocker` / `Proven-Error` claims)

### 3.2 `research/literature/notes/P001-<short-slug>.md` (For Pivotal Papers Only)
Record problem assumptions, exact mathematical formulation relevant to `M-*`, failure regimes, official code URL, and differences vs. our `L0`/`L1` setting.

---

## 4. Active Review & Cold Archive (`research/review.md` & `research/reviews/archive/review-NNN.md`)

`research/review.md` holds ONLY the latest active round. Prior closed rounds are rotated to `research/reviews/archive/review-NNN.md` via `ksks_review_rotate.py`. Issue IDs (`R-001`, `R-002`, ...) increase monotonically across rounds and never reset to `R-001`.

```markdown
---
review_round: 2
target_method_version: v0.4
created_at: 2026-12-14
reviewer_skill: ksks-review
next_issue_id: R-006
---

# Theoretical & Feasibility Review — Round 2

## Executive Summary
- **Target Method Version**: `v0.4`
- **Issue Counts**: `1` Blocker, `1` Major, `0` Minor, `0` Suggestion
- **Readiness Verdict**: Needs revision on `M-3.2` before experiment launch.

## R-004
- **Node**: `M-3.2`
- **Dimension**: Trainability
- **Severity**: Blocker
- **Evidence Type**: Proven-Error
- **Estimated Impact Layer**: L3
- **Issue**: Concise one-sentence problem statement.
- **Justification**: `[Theoretical-Derivation]` / `[Literature-Fact]` citing `Pxxx` (`Verified-FullText`) or explicit gradient derivation.
- **Blast Radius**: `M-3.2`, `M-2.1`
- **Candidate Remedies**:
  1. Option A ...
  2. Option B ...
- **Suggested Verification**: Analytical check or toy diagnostic test.
- **Status**: Open
- **Resolution Note**: Pending `ksks-revise`.
```

**Allowed Enums in Review Issue Blocks**:
- `Dimension`: `Goal-Alignment` | `Novelty-Overlap` | `Mathematical-Soundness` | `Module-Compatibility` | `Trainability` | `Engineering-Feasibility` | `Experimental-Testability`
- `Severity`: `Blocker` | `Major` | `Minor` | `Suggestion`
- `Evidence Type`: `Proven-Error` | `Grounded-Risk` | `Testable-Hypothesis`
- `Estimated Impact Layer`: `L0` | `L1` | `L2` | `L3` | `L4`
- `Status`: `Open` | `Accepted` | `Partially-Accepted` | `Rejected` | `Deferred-To-Exp`

---

## 5. Experiment Plan (`research/experiment-plan.md`)

Created during `ksks-exp-init` (Phases F1–F2) and kept synchronized by `ksks-exp-revise`.

```markdown
---
target_method_version: v0.4
last_updated: 2026-12-14
last_updated_by: ksks-exp-init
---

# Experiment Plan

## 1. Core Hypothesis Verification Matrix
| Hypothesis ID | Linked Nodes | Claim to Test | Primary Metric | Success / Falsification Criterion |
| :--- | :--- | :--- | :--- | :--- |
| H1 | `M-1`, `M-2.1` | ... | ... | ... |

## 2. Baselines & Reproducibility Sources
| Baseline | Role | Code / Checkpoint Source | Fairness & Budget Notes |
| :--- | :--- | :--- | :--- |
| ... | Primary comparison | Official repo URL / local path | Matched parameter count & update steps |

## 3. Datasets, Metrics & Fixed Controls
- **Datasets & Splits**: ...
- **Evaluation Metrics**: ...
- **Fixed Seeds & Controls**: ...

## 4. Compute Budget & Runtime Environment
- **Hardware / GPU**: ...
- **Estimated Wall-Clock per Run**: ...
- **Smoke Test Command**: ...
- **Formal Launch Command Template**: ...

## 5. Node-to-Code Mapping Table
| Node ID | Selected | Code File & Symbol | Config Key |
| :--- | :--- | :--- | :--- |
| `M-2.1` | `GRU` | `src/models/encoder.py::GRUTrajectoryEncoder` | `model.encoder.type=gru` |
| `M-3.1` | `InfoNCE` | `src/losses/contrastive.py::info_nce_loss` | `loss.contrastive_weight` |
```

---

## 6. Experiment Ledger & Per-Run Artifacts (`experiments/`)

### 6.1 `experiments/index.md`

```markdown
# Experiment Ledger

| Exp ID | Parent Exp | Mode | Method Version | Changed Nodes | Status | Primary Metrics | One-Line Takeaway |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp-001` | `None` | `init` | `v0.4` | `All (init)` | `completed` | `Acc: 78.4 +- 0.6` | Baseline pipeline verified; long-horizon tail underperforms |
| `exp-002` | `exp-001` | `bug-fix` | `v0.4` | `None` | `running` | `Pending` | Fixed detached attention mask in `encoder.py` |
```

### 6.2 `experiments/exp-NNN/run-meta.yaml`

Generated deterministically by `ksks_exp_snapshot.py`:

```yaml
exp_id: exp-002
parent_exp: exp-001
run_mode: method-revision
method_version: v0.5
method_snapshot: method-snapshot.md
created_at: "2026-12-14T14:30:00Z"
code_git_commit: "a1b2c3d4e5f6"
code_git_dirty: false
changed_nodes:
  - "M-2.1"
multi_variable_warning: false
launch_command: ""
status: planned
```

Allowed `run_mode` values: `init` | `method-revision` | `bug-fix` | `diagnostic` | `ablation`.
Allowed `status` values: `planned` | `smoke-passed` | `running` | `completed` | `invalid`.

### 6.3 `experiments/exp-NNN/analysis.md`

Produced by `ksks-exp-analyze`:

```markdown
---
exp_id: exp-001
parent_exp: None
method_version: v0.4
classification: Implementation-Bug | Protocol-Mismatch | Method-Limitation | Insufficient-Evidence | Goal-Achieved
recommended_next: ksks-exp-revise
---

# Experiment Diagnostic Analysis — `exp-001`

## 1. Observed Facts (`[Empirical-Fact]`)
- Quantitative metrics vs. baselines and `parent_exp`, seed variance, training dynamics, and intermediate node diagnostics.

## 2. Three-Layer Failure Triage & Causal Hypotheses
- **Layer 1 — Implementation Fidelity & Bug Audit**: Code/config match check against `method-snapshot.md`.
- **Layer 2 — Protocol & Baseline Fairness**: Data split, seed, evaluation metric, and compute budget parity check.
- **Layer 3 — Node-Level Method Decomposition**: Per-node (`M-*`) behavior inspection (`[Research-Hypothesis]` vs `[Empirical-Fact]`).

## 3. Verified Conclusions
- Clear statement of what is proven vs. still unverified.

## 4. Confirmed Decision & Routing
- User-confirmed action, any `method-tree.md` / Graveyard updates (or explicit note that `method-tree.md` was kept untouched for `Implementation-Bug`), and next `ksks-*` skill parameters.
```

---

## 7. Learning Queue & Study Tickets (`research/learning/`)

Created by `ksks-mark` when doubts arise mid-conversation (or initialized directly by `ksks-learn` for ad-hoc study topics) and closed by `ksks-learn` once mastered. Item IDs (`L-001`, `L-002`, ...) increase monotonically and never reset. `Closed` item files under `research/learning/items/` act as cold storage and are not loaded unless explicitly requested.

### 7.1 `research/learning/index.md`

```markdown
# Learning Queue

| ID | Type | Title | Linked Refs | Verification Tier | Status | File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L-001` | `Concept` | InfoNCE Batch-Size Sensitivity & Negative Collapse | `P001`, `M-3.1` | `Verified-FullText` | `Open` | `research/learning/items/L-001-infonce-batch-sensitivity.md` |
| `L-002` | `Paper` | Decision Transformer Return Conditioning (`P001`) | `P001`, `M-1` | `Verified-Abstract` | `Closed` | `research/learning/items/L-002-decision-transformer.md` |
```

**Allowed Enums**:
- `Type`: `Concept` | `Paper`
- `Status`: `Open` | `In-Progress` | `Closed`

### 7.2 `research/learning/items/L-NNN-<short-slug>.md`

```markdown
---
id: L-001
type: Concept | Paper
status: Open | In-Progress | Closed
created_at: 2026-12-14
closed_at: ""
linked_papers: ["P001"]
linked_nodes: ["M-3.1"]
---

# L-001: <Concise Topic or Paper Title>

## 1. Trigger Context
- **Where It Arose**: <Stage, module M-*, or paper Pxxx being discussed when the doubt surfaced>
- **Why It Matters to Our Project**: <Specific research choice, assumption, or bottleneck tied to this topic>

## 2. Concrete Questions to Resolve
- [ ] Q1: <Specific checkable question 1>
- [ ] Q2: <Specific checkable question 2>
- [ ] Q3: <Specific checkable question 3>

## 3. Source Material & Evidence Status
- **Primary Sources**: <`P001` (`Verified-FullText`), URL, `research/literature/papers/...`, or `[Needs-User-Material]`>

## 4. Distilled Takeaways
- **Core Mechanism & Formal Essence**: <Pending study; filled by ksks-learn upon closing>
- **Implications for Our Research**: <Pending study; filled by ksks-learn upon closing>
```
