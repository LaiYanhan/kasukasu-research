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

## Bundled References & Scripts

- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, strict implementation fidelity (Invariant 9), traceability (Invariant 10), and RBAC.
- [`references/method-tree-schema.md`](references/method-tree-schema.md) — Canonical `research/method-tree.md` structure for reading `[Selected]` and `Deferred-To-Exp` specs.
- [`references/artifact-schemas.md`](references/artifact-schemas.md) — Exact templates for `research/experiment-plan.md`, `experiments/index.md`, and `experiments/exp-001/run-meta.yaml`.
- [`scripts/ksks_exp_snapshot.py`](scripts/ksks_exp_snapshot.py) — Allocates `experiments/exp-001/`, snapshots `method-tree.md`, records git SHA, and writes `run-meta.yaml`.

---

## Language Mirroring & File Hygiene

- Converse and write plan prose in the **researcher's active language**.
- Keep YAML keys, table headers, `M-*` node IDs, `exp-001` identifiers, and `run-meta.yaml` status enums (`planned`, `smoke-passed`, `running`, `completed`, `invalid`) in **canonical ASCII**.
- Save all Markdown/YAML/code files in **UTF-8 without BOM**, **LF (`\n`)**, with **POSIX (`/`)** relative paths.

---

## Strict Role-Based Access Control (READ-ONLY ON METHOD TREE)

- **Reads**: `research/method-tree.md`, `research/research-goal.md`, `research/review.md` (if present), `research/experiment-plan.md` (on resume), `experiments/exp-001/run-meta.yaml` (on resume), existing codebase.
- **Writes**:
  - `research/experiment-plan.md`
  - Research implementation codebase
  - `experiments/exp-001/*` (`method-snapshot.md`, `run-meta.yaml`, `config.yaml`, `results/*`)
  - `experiments/index.md`
  - `research/status.md`
- **STRICTLY FORBIDDEN**:
  - **NEVER modify `research/method-tree.md` or `research/research-goal.md`.**
  - **NEVER silently invent algorithmic mechanisms** when a `Confirmed` node is mathematically under-specified — halt coding and surface the specification gap to the user!
  - Do NOT read `research/reviews/archive/*` unless explicitly requested.

---

## Multi-Session Phase Detection & Pre-Flight Check

On invocation, auto-detect the active phase so multi-hour GPU workflows resume seamlessly across sessions:
1. **Pre-Flight Check (First Entry)**:
   - Verify `research/method-tree.md` has `Confirmed` (or `Deferred-To-Exp`) core `L1`–`L3` nodes. If critical nodes are still `Draft`, pause and advise finishing `ksks-refine`.
   - If `research/review.md` exists and contains `Severity: Blocker` with `Status: Open`, **STOP & CONFIRM**: warn the user and proceed only if explicitly overridden.
2. **Auto-Resume Routing**:
   - No `research/experiment-plan.md` (or unconfirmed) -> Start at **Phase F1**.
   - Plan confirmed, no `experiments/exp-001/run-meta.yaml` -> Resume at **Phase F2**.
   - `exp-001/run-meta.yaml` has `status: planned` or `smoke-passed` -> Resume at **Phase F3**.
   - `exp-001/run-meta.yaml` has `status: running` (training finished or awaiting log check) -> Resume at **Phase F4**.

---

## Phase-Gated Execution Workflow

### Phase F1 — Baseline Survey & Experiment Plan (`STOP & CONFIRM` — Gate 1)
1. Inspect `research/research-goal.md`, `research/method-tree.md`, existing local code, and hardware environment (available GPUs/CPUs, disk, installed frameworks).
2. Verify reproducible baseline implementations and official evaluation protocols (using the 3-tier acquisition rules in `references/research-protocol.md` when external repos/papers are needed).
3. Draft Sections 1–4 of `research/experiment-plan.md` (`references/artifact-schemas.md`):
   - `1. Core Hypothesis Verification Matrix` (including quantitative probes for any `Deferred-To-Exp` nodes).
   - `2. Baselines & Reproducibility Sources` (budget & fairness parity notes).
   - `3. Datasets, Metrics & Fixed Controls` (splits, seeds).
   - `4. Compute Budget & Runtime Environment` (smoke command vs. formal launch command).
4. **STOP & CONFIRM (Gate 1)**: Present the baseline choices, fairness controls, metrics, and compute budget; wait for explicit user approval before writing implementation code.

**Completion Criterion**: Researcher confirms `research/experiment-plan.md` Sections 1–4.

### Phase F2 — Faithful Implementation, Node-to-Code Map & Snapshot
1. Implement (or integrate into existing codebase) the data pipeline, baselines, and `[Selected]` mechanisms from `research/method-tree.md`:
   - **Fidelity Guardrail**: Every equation, normalization, loss sign, gradient boundary, and conditioning input MUST match `method-tree.md`. If you hit an unspecified theoretical choice that affects algorithmic behavior, **STOP immediately** and ask the user (or route back to `ksks-refine`).
   - Add lightweight intermediate logging for node-level diagnostics (e.g., loss components, representation norms/entropy, gradient norms).
2. Populate `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md` linking every implemented `M-ID` and `[Selected]` choice to its exact `Code File & Symbol` and `Config Key`.
3. Create the `exp-001` snapshot and metadata using the bundled helper script:
   - **Linux / macOS**:
     ```bash
     python3 <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode init --research-dir research --exp-dir experiments
     ```
   - **Windows**:
     ```powershell
     python <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode init --research-dir research --exp-dir experiments
     ```
   - **Manual Sandbox Fallback**: If script execution is unavailable, create `experiments/exp-001/results/`, copy `research/method-tree.md` verbatim to `experiments/exp-001/method-snapshot.md`, and write `experiments/exp-001/run-meta.yaml` per `references/artifact-schemas.md`.
4. Save the exact initial hyperparameter configuration to `experiments/exp-001/config.yaml`.

**Completion Criterion**: Faithful code implemented, Node-to-Code map complete, and `experiments/exp-001/` initialized (`status: planned`).

### Phase F3 — Smoke Test & Formal Launch Gate (`STOP & CONFIRM` — Gate 2)
1. Execute a fast end-to-end smoke test (1–2 mini-batches + evaluation pass) verifying:
   - Tensor shapes and device placement across all mapped `M-*` modules.
   - Finite loss values (no NaN/Inf) and **non-zero gradients** reaching every trainable `[Selected]` module.
   - Checkpoint and structured metric output into `experiments/exp-001/results/` (clean up temporary smoke artifacts afterward).
2. Update `experiments/exp-001/run-meta.yaml` to `status: smoke-passed`.
3. **STOP & CONFIRM (Gate 2)**: Report the smoke test diagnostics (shapes, loss, gradient check) and show the exact formal launch command and expected runtime. Ask whether the agent should launch the run directly or hand off the command for the user's GPU scheduler/terminal.
4. Upon approval, record `launch_command` and set `status: running` in `experiments/exp-001/run-meta.yaml`, initialize `experiments/index.md` (`exp-001 | None | init | ... | running`), and update `research/status.md`.
   - If the job runs asynchronously for hours, pause cleanly here and tell the user to re-invoke `ksks-exp-init` once training finishes to complete Phase F4.

**Completion Criterion**: Smoke test passed, user approved launch, and `exp-001` running or completed.

### Phase F4 — Result Archiving & Handoff
1. Once `exp-001` finishes, verify final logs and archive structured summary metrics (JSON/CSV), key learning-curve summaries, and plots into `experiments/exp-001/results/`.
2. Update `experiments/exp-001/run-meta.yaml` to `status: completed`.
3. Update `experiments/index.md` with primary factual metrics and update `research/status.md` (<= 50 lines).
4. Recommend `ksks-exp-analyze` next to perform structured 3-layer diagnostics on `experiments/exp-001/`.
