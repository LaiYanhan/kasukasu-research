---
name: ksks-exp-init
description: Convert confirmed research/method-tree.md into baseline plan, initial codebase, node-to-code mapping, smoke test, and exp-001 using multi-session phase gates. Use when bootstrapping initial research experiments. Do not use for routine bug fixes.
license: MIT
metadata:
  suite: kasukasu-research
  stage: exp-init
  version: "1.0"
---

# `ksks-exp-init` — Stage F: Experiment Bootstrap & Initial Run (`F1` -> `F4`)

Bridge approved methodology (`research/method-tree.md`) into a reproducible experiment plan (`research/experiment-plan.md`), faithful baseline + method codebase with explicit Node-to-Code mapping, verified smoke test, and initial experiment (`experiments/exp-001/`) across multi-session phase gates.

## Zero-Error Startup, Scripts & Optional References

- **Do NOT read `references/*.md` on startup**: Canonical schemas for `experiment-plan.md`, `run-meta.yaml`, and `experiments/index.md` are inlined below so Turn 1 runs without extra reference reads.
- Bundled snapshot helper (run in Phase F2):
  - [`scripts/ksks_exp_snapshot.py`](scripts/ksks_exp_snapshot.py)
- Optional deep references (open ONLY for edge-case lookups; if blocked by a sandbox or symlink boundary, continue directly with the inlined templates below without retrying):
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/method-tree-schema.md`](references/method-tree-schema.md)
  - [`references/artifact-schemas.md`](references/artifact-schemas.md)
- **Zero-Error Workspace Discovery**: List the project root first, then list `research/` and `experiments/` only if they exist — never call `read_file` on missing optional files (`review.md`, `experiment-plan.md`, `exp-001/run-meta.yaml`).

---

## Strict RBAC (Read-Only on Method Tree) & Language Mirroring

- **Language Mirroring**: Converse and write plan prose in the **researcher's active language**. Keep YAML keys, table headers, `M-*` node IDs, `exp-001` identifiers, and `run-meta.yaml` status enums (`planned`, `smoke-passed`, `running`, `completed`, `invalid`) in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **RBAC**:
  - **Reads** (if present): `research/method-tree.md`, `research/research-goal.md`, `research/review.md`, `research/experiment-plan.md`, `experiments/exp-001/run-meta.yaml`, existing codebase.
  - **Writes**: `research/experiment-plan.md`, project codebase, `experiments/exp-001/*`, `experiments/index.md`, `research/status.md`.
  - **FORBIDDEN**: **NEVER modify `research/method-tree.md` or `research/research-goal.md`.** **NEVER silently invent algorithmic mechanisms** when a `Confirmed` node is under-specified — halt coding and surface the gap! Never read `research/reviews/archive/*` unless asked.

---

## Multi-Session Phase Detection & Pre-Flight Check

1. **Graceful Stage-Mismatch Check**:
   - If `research/method-tree.md` does not exist yet, explain in two lines that `ksks-exp-init` requires a confirmed `method-tree.md` and recommend starting with `ksks-explore` -> `ksks-design` (or `ksks-ask` for status guidance).
   - If critical `L1`–`L3` nodes in `method-tree.md` are still `Draft`, pause and recommend finishing `ksks-refine`.
   - If `research/review.md` exists with `Severity: Blocker` + `Status: Open`, **`STOP & CONFIRM`**: warn the user and proceed only if explicitly overridden.
2. **Auto-Resume Phase Routing**:
   - No confirmed `research/experiment-plan.md` -> **Phase F1**.
   - Plan confirmed, no `experiments/exp-001/run-meta.yaml` -> **Phase F2**.
   - `exp-001/run-meta.yaml` has `status: planned` or `smoke-passed` -> **Phase F3**.
   - `exp-001/run-meta.yaml` has `status: running` -> **Phase F4** (archive results once training completes).

---

## Phase-Gated Execution Workflow

### Phase F1 — Baseline Survey & Experiment Plan (`STOP & CONFIRM` — Gate 1)
1. Inspect `research-goal.md`, `method-tree.md`, local codebase, and hardware environment (GPUs/CPUs, disk, installed frameworks).
2. Verify reproducible baselines and official evaluation protocols (cap external verification lookups at 2–3 focused searches).
3. Draft Sections 1–4 of `research/experiment-plan.md` (template below).
4. **`STOP & CONFIRM` (Gate 1)**: Present baselines, fairness controls, metrics, and compute budget; wait for explicit user approval before writing implementation code.

### Phase F2 — Faithful Implementation, Node-to-Code Map & Snapshot
1. Implement data pipeline, baselines, and `[Selected]` mechanisms from `research/method-tree.md`:
   - **Fidelity Guardrail**: Equations, normalizations, loss signs, and gradient boundaries MUST match `method-tree.md`. Halt immediately and ask the user if any node lacks critical specs.
   - Include lightweight intermediate node diagnostics (loss components, representation rank/norms, gradient norms).
2. Populate `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md`.
3. Allocate `experiments/exp-001/`:
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode init --research-dir research --exp-dir experiments`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode init --research-dir research --exp-dir experiments`
   - **Manual Fallback**: Create `experiments/exp-001/results/`, copy `research/method-tree.md` to `experiments/exp-001/method-snapshot.md`, and write `run-meta.yaml` per template below.
4. Save exact hyperparameters and fixed seeds to `experiments/exp-001/config.yaml`.

### Phase F3 — Smoke Test & Formal Launch Gate (`STOP & CONFIRM` — Gate 2)
1. Run a fast 1–2 mini-batch smoke test verifying shapes, finite loss (no NaN/Inf), **non-zero gradients** across every trainable `[Selected]` module, and metric output; set `status: smoke-passed` in `run-meta.yaml`.
2. **`STOP & CONFIRM` (Gate 2)**: Report smoke diagnostics and exact formal launch command + estimated runtime. Ask whether to launch directly or hand off the command.
3. On approval, record `launch_command` and `status: running` in `run-meta.yaml`, initialize `experiments/index.md`, and update `research/status.md`. (Pause cleanly here for multi-hour GPU jobs.)

### Phase F4 — Result Archiving & Handoff
1. Archive final metrics (JSON/CSV), log summaries, and plots into `experiments/exp-001/results/`.
2. Set `status: completed` in `run-meta.yaml`, update `experiments/index.md` and `research/status.md` (<= 50 lines), and recommend `ksks-exp-analyze`.

---

## Inlined Canonical Artifact Templates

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
