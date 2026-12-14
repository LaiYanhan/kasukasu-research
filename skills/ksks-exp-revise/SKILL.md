---
name: ksks-exp-revise
description: Apply minimal controlled code/config changes from the diff between a parent experiment snapshot and research/method-tree.md (or analysis.md bug report) to run the next exp-NNN. Use after ksks-exp-analyze or ksks-revise. Do not use for standalone debugging.
license: MIT
metadata:
  suite: kasukasu-research
  stage: exp-revise
  version: "1.0"
---

# `ksks-exp-revise` — Controlled Incremental Experiment Iteration

Apply a minimal, strictly controlled code/config diff relative to a parent experiment (`method-revision`, `bug-fix`, `diagnostic`, or `ablation`), guard against confounding multiple changes in one run, and execute/archive the next `experiments/exp-NNN/`.

## Zero-Error Startup, Scripts & Strict File Boundaries

- **Do NOT read `references/*.md` on startup**: All diff, single-variable attribution, and `run-meta.yaml` rules are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/method-tree-schema.md`](references/method-tree-schema.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- Bundled scripts: [`scripts/ksks_method_diff.py`](scripts/ksks_method_diff.py) and [`scripts/ksks_exp_snapshot.py`](scripts/ksks_exp_snapshot.py).
- **Zero-Error Workspace Discovery**: Check project root, `research/`, and `experiments/` first before calling `read_file`.
- **Write Scope**: Modify only targeted code/config modules, `research/experiment-plan.md` (`Node-to-Code Mapping Table`), `experiments/exp-NNN/*`, `experiments/index.md`, and `research/status.md`. **Never modify `research/method-tree.md` or `research-goal.md`**, never silently tweak unrelated hyperparameters/splits/seeds, and never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Clean Experimental Discipline — Zero Internal Jargon in Chat**:
   - Converse in the **researcher's active language**.
   - Keep schema keys (`L0`–`L4`, `multi_variable_warning: true`, `STOP & CONFIRM`) internal to `run-meta.yaml` — talk plainly about *what changed relative to `exp-XXX`*, *keeping other settings fixed for a clean comparison*, *smoke test results*, and *launch command*.
2. **Silent Bookkeeping**:
   - Run `ksks_method_diff.py` and `ksks_exp_snapshot.py`, update `Node-to-Code Mapping Table`, and update `experiments/index.md` / `status.md` **silently** without narrating routine file operations.

---

## Pre-Flight & Automatic Resume

1. Check `experiments/`:
   - If `experiments/exp-001/` does not exist yet, explain briefly that `ksks-exp-revise` builds incremental runs on top of an initial baseline run and point to `ksks-exp-init`.
2. If the latest `experiments/exp-NNN/run-meta.yaml` is `status: running` and training has finished, jump directly to **Step 5 (Archive Completed Results)**.
3. Otherwise identify `parent_exp` (latest relevant `exp-XXX`) and intended `run_mode` (`method-revision` | `bug-fix` | `diagnostic` | `ablation`), then begin at **Step 1**.

---

## Execution Workflow

### Step 1 — Check Exact Method Diff Against `parent_exp`
Run `ksks_method_diff.py` comparing `experiments/<parent-exp>/method-snapshot.md` against `research/method-tree.md`:
- **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md research/method-tree.md`
- **Windows**: `python <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md research/method-tree.md`
- **Manual Fallback**: Compare `### M-*` blocks (ignoring `Experimental Evidence`) to list `changed_nodes` and check whether `len(changed_nodes) >= 2`.

Briefly summarize the exact module/bug changes to be tested against `parent_exp`.

### Step 2 — Single-Variable Attribution Check
If **two or more modules changed simultaneously (`len(changed_nodes) >= 2`)**:
- Pause and warn the researcher plainly that changing multiple modules at once will make it impossible to tell which change drove any metric improvement or drop relative to `parent_exp`.
- Ask whether they prefer to **split into one-change-at-a-time ablations** (recommended) or **run them bundled anyway** (recording `multi_variable_warning: true` in `run-meta.yaml`). Wait for their answer before editing code.

### Step 3 — Minimal Targeted Code & Config Edits
1. Using `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md` (or exact bug locations in `<parent-exp>/analysis.md`), edit **only** the affected modules and config keys.
   - If an updated module specification is mathematically ambiguous, **pause coding and ask the user** rather than guessing.
   - Lock all unrelated hyperparameters, optimizer settings, data splits, and random seeds identically to `<parent-exp>/config.yaml`.
2. Silently update `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md` if symbols or config keys changed.

### Step 4 — Snapshot `exp-NNN` & Smoke Test
1. Silently run `ksks_exp_snapshot.py --mode <run-mode> --parent <parent-exp> --changed-nodes "<comma-separated-M-IDs>" --research-dir research --exp-dir experiments` (`python3` on Linux/macOS, `python` on Windows; manual snapshot/YAML fallback if sandboxed) and save `experiments/exp-NNN/config.yaml`.
2. Run a fast targeted smoke test verifying shapes, finite loss, and non-zero gradients on modified components; set `status: smoke-passed` in `run-meta.yaml`.

### Step 5 — Launch Confirmation & Post-Run Archiving
1. Present a concise pre-launch check (`exp-NNN` vs `parent_exp`, exact diff summary, smoke test status, and formal launch command) and wait for approval to launch or hand off the command.
2. On launch, silently set `status: running` and `launch_command` in `run-meta.yaml`, append the row to `experiments/index.md`, and update `research/status.md`.
3. **Post-Run Archiving**: Once training finishes, archive metrics/logs/plots into `experiments/exp-NNN/results/`, set `status: completed` in `run-meta.yaml`, silently update `experiments/index.md` and `research/status.md` (<= 50 lines), report the key outcomes concisely, and suggest `ksks-exp-analyze`.
