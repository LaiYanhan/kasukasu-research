---
name: ksks-exp-init
description: Convert confirmed research/method-tree.md into a baseline plan, faithful initial codebase, module-to-code mapping, smoke test, and exp-001 across step-by-step gates. Use when bootstrapping initial research experiments. Do not use for routine bug fixes.
license: MIT
metadata:
  suite: kasukasu-research
  stage: exp-init
  version: "1.0"
---

# `ksks-exp-init` — Initial Experiment Setup & `exp-001`

Turn an approved method design (`research/method-tree.md`) into a fair experiment plan (`research/experiment-plan.md`), faithful baseline + method implementation, verified smoke test, and initial run (`experiments/exp-001/`), resuming seamlessly across sessions.

## Zero-Error Startup, Scripts & Strict File Boundaries

- **Do NOT read `references/*.md` on startup**: All canonical schemas for `experiment-plan.md`, `run-meta.yaml`, and `experiments/index.md` are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md), [`references/method-tree-schema.md`](references/method-tree-schema.md), and [`references/artifact-schemas.md`](references/artifact-schemas.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- Bundled snapshot script: [`scripts/ksks_exp_snapshot.py`](scripts/ksks_exp_snapshot.py).
- **Zero-Error Workspace Discovery**: Check project root first, then inspect `research/` and `experiments/` only if they exist.
- **Write Scope**: Write `research/experiment-plan.md`, project codebase, `experiments/exp-001/*`, `experiments/index.md`, `research/knowledge/insights.md` (marking consumed `Open` baseline/fairness takeaways `Applied`), and `research/status.md`. **Never modify `research/method-tree.md` or `research-goal.md`**, and never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Plain Engineering & Research Language**:
   - Converse in the **researcher's active language**.
   - Keep internal labels (`Phase F1`–`F4`, `Gate 1/2`, `L0`–`L4`, `STOP & CONFIRM`) **out of chat replies** — talk naturally about *experiment plan & baselines*, *code implementation*, *smoke test check*, *launching `exp-001`*, and *saving results*.
2. **Silent Bookkeeping**:
   - Run `ksks_exp_snapshot.py`, update `Node-to-Code Mapping Table`, write `run-meta.yaml`, and refresh `status.md` **silently** without announcing clerical file chores.

---

## Pre-Flight & Automatic Session Resume

1. Check `research/`:
   - If `research/method-tree.md` does not exist yet, explain briefly that `ksks-exp-init` builds from a settled method design and point to `ksks-explore` / `ksks-design` (or `ksks-ask`).
   - If core modules in `method-tree.md` are still undecided (`Draft`), suggest finishing them in `ksks-refine` first.
   - If `research/review.md` has unresolved `Blocker` items, flag them plainly and ask whether the user wants to resolve them in `ksks-revise` before coding.
2. Resume from current workspace state automatically:
   - No confirmed `research/experiment-plan.md` -> **Step 1 (Plan & Baselines)**.
   - Plan confirmed, no `experiments/exp-001/run-meta.yaml` -> **Step 2 (Implementation & Snapshot)**.
   - `exp-001/run-meta.yaml` is `planned` or `smoke-passed` -> **Step 3 (Smoke Test & Launch)**.
   - `exp-001/run-meta.yaml` is `running` -> **Step 4 (Archive Results)**.

---

## Execution Workflow

### Step 1 — Baselines, Evaluation Setup & Compute Plan
1. Inspect `research-goal.md`, `method-tree.md`, `knowledge/index.md` & `knowledge/insights.md` (if present — incorporating any `Open` baseline/training-fairness takeaways and consulting relevant `Pxxx`/`K-NNN` notes before finalizing baselines, then marking consumed takeaways `Applied`), existing local code, and available GPU/CPU resources.
2. Verify reproducible baseline sources and evaluation protocols (2–3 focused searches max if external verification is needed).
3. Draft Sections 1–4 of `research/experiment-plan.md` (schema below) and present the proposed baselines, fairness controls, metrics, and compute budget cleanly.
4. **Wait for explicit user confirmation** on the experiment plan before implementing the codebase.

### Step 2 — Faithful Implementation & `exp-001` Snapshot
1. Implement the data pipeline, baselines, and `[Selected]` modules from `research/method-tree.md`:
   - **Fidelity Rule**: Every equation, normalization, loss sign, and gradient stop must match `method-tree.md`. If a module lacks a critical mathematical detail that affects algorithmic behavior, **pause coding and ask the user** rather than inventing silent heuristics.
   - Log lightweight intermediate module signals (loss terms, representation norms/entropy, gradient norms) to aid later diagnosis.
2. Silently populate `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md`, run `ksks_exp_snapshot.py --mode init --research-dir research --exp-dir experiments` (`python3` on Linux/macOS, `python` on Windows; manual directory/snapshot creation if sandboxed), and save `experiments/exp-001/config.yaml`.

### Step 3 — Smoke Test & Launch Confirmation
1. Execute a fast 1–2 batch smoke test verifying tensor shapes, finite losses (no NaN/Inf), **non-zero gradients** across every trainable module, and metric logging; update `run-meta.yaml` to `status: smoke-passed`.
2. Report the smoke test check concisely alongside the exact formal launch command and expected runtime, and ask whether to launch directly or let the user run it on their terminal/cluster.
3. Once approved, silently record `launch_command` and `status: running` in `run-meta.yaml`, initialize `experiments/index.md`, and update `research/status.md`. (Pause cleanly here for long GPU runs.)

### Step 4 — Archive Completed Results
Once `exp-001` finishes, save structured metrics, log summaries, and plots into `experiments/exp-001/results/`, set `status: completed` in `run-meta.yaml`, silently update `experiments/index.md` and `research/status.md` (<= 50 lines), summarize the raw results briefly, and suggest `ksks-exp-analyze` next.

---

## Canonical On-Disk File Schemas (Exact ASCII Keys)

### 1. `research/experiment-plan.md`
```markdown
---
target_method_version: v0.3
last_updated: YYYY-MM-DD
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
| ... | Primary | Official repo / local path | Matched steps & capacity |

## 3. Datasets, Metrics & Fixed Controls
- **Datasets & Splits**: ...
- **Evaluation Metrics**: ...
- **Fixed Seeds & Controls**: ...

## 4. Compute Budget & Runtime Environment
- **Hardware / GPU**: ...
- **Smoke Test Command**: ...
- **Formal Launch Command Template**: ...

## 5. Node-to-Code Mapping Table
| Node ID | Selected | Code File & Symbol | Config Key |
| :--- | :--- | :--- | :--- |
| `M-2.1` | `GRU` | `src/models/encoder.py::GRUEncoder` | `model.encoder=gru` |
```

### 2. `experiments/exp-001/run-meta.yaml` & `experiments/index.md`
```yaml
exp_id: exp-001
parent_exp: None
run_mode: init
method_version: v0.3
method_snapshot: method-snapshot.md
code_git_commit: "<sha-or-non-git>"
code_git_dirty: false
changed_nodes: []
multi_variable_warning: false
launch_command: ""
status: planned
```
`experiments/index.md` columns: `| Exp ID | Parent Exp | Mode | Method Version | Changed Nodes | Status | Primary Metrics | One-Line Takeaway |`.
