<!-- GENERATED FROM shared/references/artifact-schemas.md — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py -->

# Canonical Research & Experiment Artifact Schemas

Structural contracts for persistent workspace files outside `research/method-tree.md`. Keep YAML keys, parser headings, ID tokens, and status enums in exact ASCII where scripts parse them; write prose in the user's active language; save in UTF-8 LF with POSIX `/` paths. All `<...>` markers below are domain-neutral placeholders.

---

## 1. Session Dashboard (`research/status.md`, <= 50 Lines)

Updated silently at the end of write-capable skill turns so fresh sessions see live state without scanning cold files.

```markdown
# Research Status Dashboard

- **Last Updated**: YYYY-MM-DD (`<skill-name>`)
- **Current Stage**: <Current workflow stage summary>
- **Goal Status**: <Draft | Confirmed> (`research/research-goal.md`)
- **Method Version**: `<vX.Y | None yet>` (`research/method-tree.md`)
- **Node Summary**: <N Confirmed, N Deferred-To-Exp, N Draft, N Needs-Revision>
- **Active Review**: <Round N (X Open, Y Resolved) | None>
- **Latest Experiment**: `<exp-NNN | None>` (`<status>`)
- **Learning & Knowledge**: `<N>` Open study items (`research/learning/index.md`), `<M>` notes (`research/knowledge/index.md`), `<K>` Open takeaways (`research/knowledge/insights.md`)
- **Active Blockers**:
  - <Concise blocker or pending user decision>
- **Recommended Next Skill**: `<ksks-*>` (<one-line reason>)
```

---

## 2. Research Goal (`research/research-goal.md`)

Contains **six fixed sections**. Section 1 is strictly **append-only** — never overwrite or paraphrase away the user's raw initial idea.

```markdown
---
status: Draft | Confirmed
last_updated: YYYY-MM-DD
last_updated_by: ksks-explore
---

# Research Goal

## 1. Original Idea (Append-Only)
- [YYYY-MM-DD] <Exact verbatim user prompt or initial raw research idea>

## 2. Confirmed Research Goal (L0)
- **Problem Statement**: <...>
- **Target Gap in Literature**: <...>
- **Core Research Question**: <...>
- **Success Definition**: <...>

## 3. Scope & Explicit Non-Goals
- **In Scope**: <...>
- **Explicit Non-Goals**: <...>

## 4. Constraints
- **Compute & Hardware**: <...>
- **Data / Environment**: <...>
- **Target Benchmarks / Baselines**: <...>

## 5. Open Questions
- <...>

## 6. Goal Evolution Log
- `YYYY-MM-DD` (`ksks-explore`): <Concise log of scope update>
```

### 2.1 Cross-Model Direction Discussion (`research/discussion.md`)

```markdown
---
target: research/research-goal.md
status: Open | Resolved
last_updated: YYYY-MM-DD
---

# Cross-Model Direction Discussion

## 1. Clarified & Defended Points
- **<Topic>**: <Critique raised -> User's defense/clarification -> Settled boundary>

## 2. Contested Points (Unresolved Disagreements)
- **<Topic>**:
  - Critique: <...>
  - User Defense: <...>
  - Remaining Gap: <...>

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
| P001 | YYYY | <Verified Paper Title> | <URL or DOI> | `Verified-FullText` | <Verified one-line summary> | `L0`, `M-1` | `research/literature/<file>.pdf` |
| P002 | YYYY | <Memory Lead> [UNVERIFIED] | `Unverified` | `Unverified-Memory` | [UNVERIFIED] <Unchecked recall to verify> | `M-2.1` | `-` |
```

**Verification Tier Enum**: `Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory` (MUST include `[UNVERIFIED]` marker; forbidden as sole evidence for `[Selected]` choices or `Blocker` / `Proven-Error` claims).

### 3.2 `research/literature/notes/P001-<short-slug>.md`
Standalone or comparative single-paper notes written for human reading comfort by `ksks-learn` or `ksks-digest` (follows the adaptive note rules in Section 7.2).

---

## 4. Active Review & Cold Archive (`research/review.md` & `research/reviews/archive/review-NNN.md`)

`research/review.md` holds ONLY the latest active round. Closed rounds rotate to `research/reviews/archive/review-NNN.md` via `ksks_review_rotate.py` with monotonically increasing `R-NNN` IDs.

```markdown
---
review_round: 1
target_method_version: v0.1
created_at: YYYY-MM-DD
reviewer_skill: ksks-review
next_issue_id: R-002
---

# Theoretical & Feasibility Review — Round 1

## Executive Summary
- **Target Method Version**: `v0.1`
- **Issue Counts**: `<N>` Blocker, `<N>` Major, `<N>` Minor, `<N>` Suggestion
- **Readiness Verdict**: <One-line readiness summary>

## R-001
- **Node**: `<M-id>`
- **Dimension**: <Allowed Dimension Enum>
- **Severity**: <Blocker | Major | Minor | Suggestion>
- **Evidence Type**: <Proven-Error | Grounded-Risk | Testable-Hypothesis>
- **Estimated Impact Layer**: <L0 | L1 | L2 | L3 | L4>
- **Issue**: <Concise one-sentence problem statement>
- **Justification**: <Verified citation or explicit mathematical/interface derivation>
- **Blast Radius**: `<M-id>`, ...
- **Candidate Remedies**:
  1. <Option A>
  2. <Option B>
- **Suggested Verification**: <Analytical check or diagnostic test>
- **Status**: Open
- **Resolution Note**: Pending `ksks-revise`.
```

**Allowed Enums**:
- `Dimension`: `Goal-Alignment` | `Novelty-Overlap` | `Mathematical-Soundness` | `Module-Compatibility` | `Trainability` | `Engineering-Feasibility` | `Experimental-Testability`
- `Severity`: `Blocker` | `Major` | `Minor` | `Suggestion`
- `Evidence Type`: `Proven-Error` | `Grounded-Risk` | `Testable-Hypothesis`
- `Estimated Impact Layer`: `L0` | `L1` | `L2` | `L3` | `L4`
- `Status`: `Open` | `Accepted` | `Partially-Accepted` | `Rejected` | `Deferred-To-Exp`

---

## 5. Experiment Plan (`research/experiment-plan.md`)

```markdown
---
target_method_version: v0.1
last_updated: YYYY-MM-DD
last_updated_by: ksks-exp-init
---

# Experiment Plan

## 1. Core Hypothesis Verification Matrix
| Hypothesis ID | Linked Nodes | Claim to Test | Primary Metric | Success / Falsification Criterion |
| :--- | :--- | :--- | :--- | :--- |
| H1 | `M-1` | <...> | <...> | <...> |

## 2. Baselines & Reproducibility Sources
| Baseline | Role | Code / Checkpoint Source | Fairness & Budget Notes |
| :--- | :--- | :--- | :--- |
| <Baseline Name> | <Role> | <Repo URL or local path> | <Matched controls> |

## 3. Datasets, Metrics & Fixed Controls
- **Datasets & Splits**: <...>
- **Evaluation Metrics**: <...>
- **Fixed Seeds & Controls**: <...>

## 4. Compute Budget & Runtime Environment
- **Hardware / GPU**: <...>
- **Estimated Wall-Clock per Run**: <...>
- **Smoke Test Command**: `<...>`
- **Formal Launch Command Template**: `<...>`

## 5. Node-to-Code Mapping Table
| Node ID | Selected | Code File & Symbol | Config Key |
| :--- | :--- | :--- | :--- |
| `<M-id>` | `<Selected Name>` | `<path/to/file.py::Symbol>` | `<config.key>` |
```

---

## 6. Experiment Ledger & Per-Run Artifacts (`experiments/`)

### 6.1 `experiments/index.md`

```markdown
# Experiment Ledger

| Exp ID | Parent Exp | Mode | Method Version | Changed Nodes | Status | Primary Metrics | One-Line Takeaway |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp-001` | `None` | `init` | `v0.1` | `All (init)` | `completed` | `<metric summary>` | <One-line empirical observation> |
```

### 6.2 `experiments/exp-NNN/run-meta.yaml`

```yaml
exp_id: exp-001
parent_exp: None
run_mode: init
method_version: v0.1
method_snapshot: method-snapshot.md
created_at: "YYYY-MM-DDTHH:MM:SSZ"
code_git_commit: "<git-sha>"
code_git_dirty: false
changed_nodes: []
multi_variable_warning: false
launch_command: ""
status: planned
```
Allowed `run_mode`: `init` | `method-revision` | `bug-fix` | `diagnostic` | `ablation`.
Allowed `status`: `planned` | `smoke-passed` | `running` | `completed` | `invalid`.

### 6.3 `experiments/exp-NNN/analysis.md`

```markdown
---
exp_id: exp-001
parent_exp: None
method_version: v0.1
classification: Implementation-Bug | Protocol-Mismatch | Method-Limitation | Insufficient-Evidence | Goal-Achieved
recommended_next: ksks-exp-revise
---

# Experiment Diagnostic Analysis — `exp-001`

## 1. Observed Facts (`[Empirical-Fact]`)
- <Quantitative metrics, curves, variance, and intermediate diagnostics>

## 2. Three-Layer Failure Triage & Causal Hypotheses
- **Layer 1 — Implementation Fidelity & Bug Audit**: <...>
- **Layer 2 — Protocol & Baseline Fairness**: <...>
- **Layer 3 — Node-Level Method Decomposition**: <...>

## 3. Verified Conclusions
- <Proven facts vs. remaining unverified hypotheses>

## 4. Confirmed Decision & Routing
- <User-confirmed action and next skill routing>
```

---

## 7. Academic Knowledge Vault & Research Takeaways (`research/knowledge/`)

### 7.1 `research/knowledge/index.md`

```markdown
# Knowledge Library

| ID | Kind | Title | Core Summary | Related Sources | File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `K-001` | `Concept` | <Concept or Mechanism Title> | <One-line summary> | `<Pxxx or ->` | `research/knowledge/concepts/K-001-<slug>.md` |
| `P001` | `Paper` | <Paper Short Title> | <One-line summary> | `P001` | `research/literature/notes/P001-<slug>.md` |
```
Allowed `Kind`: `Concept` | `Paper`.

### 7.2 Adaptive Human-First Notes (`research/knowledge/concepts/K-NNN-<slug>.md` & `research/literature/notes/Pxxx-<slug>.md`)

```markdown
---
id: <K-NNN or Pxxx>
title: <Note Title>
tags: [<tag1>, <tag2>]
sources: ["<Pxxx>"]
updated: YYYY-MM-DD
---

# <Note Title>

<Adaptive human-readable prose following the natural structure of the subject — no rigid boilerplate meta-headings>
```

**Note-Writing Rules**:
1. **Universal Micro-Habits**:
   - **Bold** newly defined terms and use numbered or bulleted lists (`1. 2. 3.` / `-`) for multi-step derivations and parallel cases, while keeping sentence wording direct and free of stock *"not X, but Y"* (*"不是……而是……"*) contrast clichés, rhetorical self-Q&A transitions, throat-clearing filler, or meta-announcements.
   - Use sparse, topic-specific subheadings only when switching sub-topics; never force fixed boilerplate section titles across all notes.
   - Precede every equation, definition, or module step with 1–2 plain sentences explaining *why* it is introduced.
   - Define every mathematical symbol immediately below its equation, and add brief `>` inline callouts (e.g., `> Note: ...` / `> 注：...`) where helpful to unpack plain intuition, hidden assumptions, or why a specific term/constraint exists.
   - **Strict Evidence Honesty**: Never fabricate or speculate "flaws" just to fill a section. Distinguish verified limitations from stated scope assumptions and unverified open questions.
2. **Adaptive Narrative Flow by Subject Type**:
   - **Foundational Concept / Mathematical Tool / Standalone Module**: What transformation or object it defines (inputs/outputs & intuition) -> formal definition and step-by-step computation -> key properties, prerequisites, or common points of confusion (only if applicable).
   - **Standalone / Frontier Paper**: Specific problem setup and entry angle -> core architecture / formulation walkthrough (with a compact ASCII dataflow diagram when multiple components interact) -> what the experiments actually establish, explicit assumptions/boundaries, and open unverified questions for new regimes.
   - **Multi-Paper Lineage / Evolution** *(only when an explicit historical progression exists)*: Prior bottleneck `↓` subsequent modification chain -> key mechanism differences -> resolved bottlenecks vs. remaining open problems.

### 7.3 `research/knowledge/insights.md`

```markdown
# Research Takeaways from Study

## I-001: <One-line plain-language takeaway title>
- **Status**: Open
- **From Notes**: `<K-NNN>`, `<Pxxx>`
- **Relevant To**: <Target open question, module, or baseline control>
- **Takeaway**: <Plain-language explanation of what the notes imply and what adjustment to consider>
```
Allowed `Status`: `Open` | `Applied` | `Dismissed`.

---

## 8. Learning Queue (`research/learning/`)

### 8.1 `research/learning/index.md`

```markdown
# Learning Queue

| ID | Type | Title | Related Papers | Linked Notes | Status | File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L-001` | `Concept` | <Concept or Paper Topic> | `<Pxxx or ->` | `<K-NNN / Pxxx or ->` | `Open` | `research/learning/items/L-001-<slug>.md` |
```
Allowed `Type`: `Concept` | `Paper`. Allowed `Status`: `Open` | `In-Progress` | `Closed`.

### 8.2 `research/learning/items/L-NNN-<short-slug>.md`

```markdown
---
id: L-001
type: Concept | Paper
status: Open | In-Progress | Closed
created_at: YYYY-MM-DD
closed_at: ""
linked_papers: []
linked_notes: []
---

# L-001: <Topic or Paper Title>

当时为什么记下这个问题：
<Plain-language context on where this question surfaced and what project question it relates to>

要搞懂的具体问题：
- [ ] Q1: <Concrete question 1>
- [ ] Q2: <Concrete question 2>

参考资料：
- <Linked Pxxx / local file path / existing K-NNN note>
```
