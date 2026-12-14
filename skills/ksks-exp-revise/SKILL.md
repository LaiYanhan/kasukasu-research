---
name: ksks-exp-revise
description: Apply minimal controlled code/config changes from the diff between a parent experiment snapshot and research/method-tree.md (or analysis.md bug report) to run the next exp-NNN. Use after ksks-exp-analyze or ksks-revise. Do not use for standalone debugging.
license: MIT
metadata:
  suite: kasukasu-research
  stage: exp-revise
  version: "1.0"
---

# `ksks-exp-revise` — Stage H: Controlled Incremental Experiment Iteration

Execute a disciplined, minimal-diff code/config update relative to a `parent_exp` — supporting `method-revision`, `bug-fix`, `diagnostic`, and `ablation` run modes — while enforcing a hard multi-variable attribution gate before allocating and running the next `experiments/exp-NNN/`.

## Bundled References & Scripts

- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, implementation fidelity (Invariant 9), lineage traceability (Invariant 10), and RBAC.
- [`references/method-tree-schema.md`](references/method-tree-schema.md) — Canonical `research/method-tree.md` structure.
- [`scripts/ksks_method_diff.py`](scripts/ksks_method_diff.py) — Deterministic node-level Method Tree diff and `multi_variable_warning` detector.
- [`scripts/ksks_exp_snapshot.py`](scripts/ksks_exp_snapshot.py) — Allocates sequential `experiments/exp-NNN/`, snapshots `method-tree.md`, records git SHA, and generates `run-meta.yaml`.

---

## Language Mirroring & File Hygiene

- Converse and summarize experiment plans in the **researcher's active language**.
- Keep all YAML keys, `run_mode` values (`method-revision`, `bug-fix`, `diagnostic`, `ablation`), `status` enums (`planned`, `smoke-passed`, `running`, `completed`, `invalid`), `M-*` node IDs, and `exp-NNN` tokens in **canonical ASCII**.
- Save all files in **UTF-8 without BOM**, **LF (`\n`)**, with **POSIX (`/`)** paths.

---

## Strict Role-Based Access Control (READ-ONLY ON METHOD TREE)

- **Reads**:
  - `research/method-tree.md`
  - `experiments/<parent-exp>/method-snapshot.md`, `run-meta.yaml`, `config.yaml`, and `analysis.md`
  - `research/experiment-plan.md` (`Node-to-Code Mapping Table`), `experiments/index.md`, `research/status.md`
  - Project implementation codebase
- **Writes**:
  - Targeted modules/configs in project codebase
  - `research/experiment-plan.md` (updated `Node-to-Code Mapping Table`)
  - `experiments/exp-NNN/*` (`method-snapshot.md`, `run-meta.yaml`, `config.yaml`, `results/*`)
  - `experiments/index.md`
  - `research/status.md`
- **STRICTLY FORBIDDEN**:
  - **NEVER modify `research/method-tree.md` or `research/research-goal.md`.**
  - **NEVER silently tweak unrelated hyperparameters, data splits, evaluation scripts, or random seeds** alongside a method revision or bug fix.
  - Do NOT read `research/reviews/archive/*` unless explicitly requested.

---

## Multi-Session Resume Check

On invocation, inspect `experiments/index.md` and the latest `experiments/exp-NNN/run-meta.yaml`:
- If an in-flight `exp-NNN` created by `ksks-exp-revise` already has `status: running` and training has completed, jump directly to **Step 5 (Post-Run Archiving)**.
- Otherwise, identify `parent_exp` (default: latest relevant `exp-XXX` whose `analysis.md` or lineage anchors this iteration) and active `run_mode` (`method-revision`, `bug-fix`, `diagnostic`, or `ablation`), then begin at **Step 1**.

---

## Execution Workflow

### Step 1 — Deterministic Method Diff Against Parent Snapshot
Run `ksks_method_diff.py` comparing `experiments/<parent-exp>/method-snapshot.md` against current `research/method-tree.md`:
- **Linux / macOS**:
  ```bash
  python3 <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md research/method-tree.md
  ```
- **Windows**:
  ```powershell
  python <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md research/method-tree.md
  ```
- **Manual Sandbox Fallback**: If shell execution is unavailable, compare every `### M-*` block (`Layer`, `Status`, `Selected`, `Candidates`, `Decision Boundaries`, `Deferred Experimental Criteria`, `Cross-Dependencies`) manually and compute `changed_nodes` and `multi_variable_warning = (len(changed_nodes) >= 2)`.

Display the exact `-` / `+` node changes to the user and verify consistency with the intended `run_mode`:
- In `bug-fix` or pure probe `diagnostic` mode, `changed_nodes` is normally `[]` (verify defects come directly from `experiments/<parent-exp>/analysis.md`).
- In `method-revision` or `ablation` mode, verify `changed_nodes` matches the confirmed updates.

**Completion Criterion**: Exact `changed_nodes` list and `multi_variable_warning` flag computed deterministically.

### Step 2 — Multi-Variable Attribution Gate (`STOP & CONFIRM`)
Check `len(changed_nodes)`:
- **If `len(changed_nodes) >= 2` (`multi_variable_warning: true`)**:
  > **STOP & CONFIRM (Attribution Warning)**: Explicitly warn the researcher that changing multiple method nodes simultaneously (`changed_nodes`) prevents clean causal attribution if metrics improve or degrade relative to `parent_exp`. Ask the researcher to choose:
  > 1. **Split into Controlled Ablation Sequence (Recommended)**: Test one `M-ID` change per `exp-NNN` step.
  > 2. **Proceed Bundled**: Run all `changed_nodes` together now (`multi_variable_warning: true` will be recorded permanently in `run-meta.yaml`).
  Wait for the researcher's explicit answer before editing code or creating the snapshot.

**Completion Criterion**: Single-variable discipline verified, or explicit user confirmation obtained for a bundled multi-node run.

### Step 3 — Minimal Targeted Code & Config Edits
1. Look up affected files/symbols in `research/experiment-plan.md` (`## 5. Node-to-Code Mapping Table`) or the exact bug locations documented in `experiments/<parent-exp>/analysis.md`:
   - Modify **ONLY** the code modules and config keys corresponding to `changed_nodes` (or the diagnosed bug / diagnostic probe).
   - **Fidelity Guardrail**: If implementing an updated `[Selected]` node exposes an unspecified equation or boundary ambiguity, **STOP coding** and surface the gap to the user rather than guessing.
   - Keep all unrelated hyperparameters, optimizer settings, dataset splits, baselines, and random seeds strictly identical to `experiments/<parent-exp>/config.yaml`.
2. Update `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md` if any class, function, file path, or config key changed.

**Completion Criterion**: Minimal diff applied cleanly; all control variables locked to `parent_exp`.

### Step 4 — Allocate `exp-NNN` Snapshot & Targeted Smoke Test
1. Run `ksks_exp_snapshot.py` to allocate the next sequential `experiments/exp-NNN/` directory, copy `method-snapshot.md`, record git commit/dirty state, and write `run-meta.yaml`:
   - **Linux / macOS**:
     ```bash
     python3 <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode <run-mode> --parent <parent-exp> --changed-nodes "<comma-separated-M-IDs>" --research-dir research --exp-dir experiments
     ```
   - **Windows**:
     ```powershell
     python <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode <run-mode> --parent <parent-exp> --changed-nodes "<comma-separated-M-IDs>" --research-dir research --exp-dir experiments
     ```
   - **Manual Sandbox Fallback**: Allocate next `experiments/exp-NNN/results/`, copy `research/method-tree.md` to `method-snapshot.md`, and write `run-meta.yaml` manually (`multi_variable_warning: true` when `len(changed_nodes) >= 2`).
2. Write `experiments/exp-NNN/config.yaml` (diffing cleanly against `<parent-exp>/config.yaml`).
3. Run a fast targeted smoke test verifying shapes, finite loss, non-zero gradients on modified components, and logging; update `run-meta.yaml` to `status: smoke-passed`.

**Completion Criterion**: `experiments/exp-NNN/` created, `config.yaml` saved, and smoke test passed.

### Step 5 — Launch Gate (`STOP & CONFIRM`) & Result Archiving
1. **STOP & CONFIRM (Launch Gate)**: Present a concise pre-launch summary (`exp-NNN`, `parent_exp`, `run_mode`, `changed_nodes`, code/config diff summary, smoke test check, and exact launch command). Wait for user approval to launch directly or hand off the command.
2. Upon launch, set `status: running` and `launch_command` in `experiments/exp-NNN/run-meta.yaml`, append the row to `experiments/index.md`, and update `research/status.md` (safe pause point for long GPU runs).
3. **Post-Run Archiving (Same Session or Resumed Session)**:
   - Archive structured metrics, log summaries, and plots into `experiments/exp-NNN/results/`.
   - Set `status: completed` in `run-meta.yaml`, fill primary metrics in `experiments/index.md`, and update `research/status.md` (<= 50 lines).
   - Recommend `ksks-exp-analyze` next to evaluate `exp-NNN` against `<parent-exp>`.
