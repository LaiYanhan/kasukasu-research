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

## Zero-Error Startup, Scripts & Optional References

- **Do NOT read `references/*.md` on startup**: All diff, multi-variable gate, and `run-meta.yaml` contracts are inlined below so Turn 1 runs without extra reference reads.
- Bundled scripts:
  - [`scripts/ksks_method_diff.py`](scripts/ksks_method_diff.py) — Deterministic node-level Method Tree diff and `multi_variable_warning` detector.
  - [`scripts/ksks_exp_snapshot.py`](scripts/ksks_exp_snapshot.py) — Allocates sequential `experiments/exp-NNN/`, snapshots `method-tree.md`, records git SHA, and writes `run-meta.yaml`.
- Optional deep references (open ONLY for edge-case lookups; if blocked by a sandbox or symlink boundary, continue directly with the inlined contracts below without retrying):
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/method-tree-schema.md`](references/method-tree-schema.md)
- **Zero-Error Workspace Discovery**: List the project root, `research/`, and `experiments/` first before calling `read_file` so missing files never trigger read errors.

---

## Strict RBAC (Read-Only on Method Tree) & Language Mirroring

- **Language Mirroring**: Converse and summarize experiment plans in the **researcher's active language**. Keep YAML keys, `run_mode` values (`method-revision` | `bug-fix` | `diagnostic` | `ablation`), `status` enums (`planned` | `smoke-passed` | `running` | `completed` | `invalid`), `M-*` node IDs, and `exp-NNN` tokens in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **RBAC**:
  - **Reads** (if present): `research/method-tree.md`, `experiments/<parent-exp>/*`, `research/experiment-plan.md`, `experiments/index.md`, `research/status.md`, project codebase.
  - **Writes**: Targeted code/config modules, `research/experiment-plan.md` (updated `Node-to-Code Mapping Table`), `experiments/exp-NNN/*`, `experiments/index.md`, `research/status.md`.
  - **FORBIDDEN**: **NEVER modify `research/method-tree.md` or `research/research-goal.md`.** **NEVER silently tweak unrelated hyperparameters, data splits, metrics, or seeds.** Never read `research/reviews/archive/*` unless asked.

---

## Pre-Flight & Multi-Session Resume Check

1. Inspect `experiments/`:
   - **Graceful Stage-Mismatch Fast-Path**: If `experiments/exp-001/` does not exist yet, explain concisely that `ksks-exp-revise` iterates from an existing parent experiment and recommend running `ksks-exp-init` first to bootstrap `experiment-plan.md` and `exp-001`.
2. **Resume Check**: If the latest `experiments/exp-NNN/run-meta.yaml` already has `status: running` and training has finished, jump directly to **Step 5 (Post-Run Archiving)**.
3. Otherwise identify `parent_exp` (latest relevant `exp-XXX`) and intended `run_mode` (`method-revision`, `bug-fix`, `diagnostic`, or `ablation`), then begin at **Step 1**.

---

## Execution Workflow

### Step 1 — Deterministic Method Diff Against Parent Snapshot
Compare `experiments/<parent-exp>/method-snapshot.md` against current `research/method-tree.md`:
- **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md research/method-tree.md`
- **Windows**: `python <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md research/method-tree.md`
- **Manual Sandbox Fallback**: Compare every `### M-*` block (`Layer`, `Status`, `Selected`, `Candidates`, `Decision Boundaries`, `Deferred Experimental Criteria`, `Cross-Dependencies`, ignoring `Experimental Evidence`) and compute `changed_nodes` and `multi_variable_warning = (len(changed_nodes) >= 2)`.

Display exact `-` / `+` node changes to the user and verify consistency with `run_mode` (`bug-fix` and pure probe `diagnostic` runs normally have `changed_nodes: []`, driven by `experiments/<parent-exp>/analysis.md`).

**Completion Criterion**: Exact `changed_nodes` list and `multi_variable_warning` flag computed deterministically.

### Step 2 — Multi-Variable Attribution Gate (`STOP & CONFIRM`)
- **If `len(changed_nodes) >= 2` (`multi_variable_warning: true`)**:
  > **STOP & CONFIRM (Attribution Warning)**: Warn the researcher that modifying multiple `M-*` nodes simultaneously (`changed_nodes`) prevents attributing metric shifts to a single variable. Ask the researcher to choose:
  > 1. **Split into Controlled Single-Node Ablations (Recommended)**: Test one `M-ID` change per `exp-NNN` run.
  > 2. **Proceed Bundled**: Run all `changed_nodes` together (`multi_variable_warning: true` recorded permanently in `run-meta.yaml`).
  Wait for explicit confirmation before modifying code or creating the snapshot.

**Completion Criterion**: Single-variable discipline verified, or explicit user confirmation obtained for a bundled run.

### Step 3 — Minimal Targeted Code & Config Edits
1. Using `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md` (or exact bug locations in `<parent-exp>/analysis.md`), edit **ONLY** affected modules and config keys.
   - **Fidelity Guardrail**: If an updated `[Selected]` node is mathematically ambiguous, **STOP coding** and surface the gap rather than inventing silent heuristics.
   - Lock all unrelated hyperparameters, data splits, and random seeds identically to `<parent-exp>/config.yaml`.
2. Update `## 5. Node-to-Code Mapping Table` in `research/experiment-plan.md` if symbols or config keys changed.

**Completion Criterion**: Minimal diff applied; control variables locked to `parent_exp`.

### Step 4 — Allocate `exp-NNN` Snapshot & Targeted Smoke Test
1. Allocate the next sequential `experiments/exp-NNN/`:
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode <run-mode> --parent <parent-exp> --changed-nodes "<comma-separated-M-IDs>" --research-dir research --exp-dir experiments`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_exp_snapshot.py --mode <run-mode> --parent <parent-exp> --changed-nodes "<comma-separated-M-IDs>" --research-dir research --exp-dir experiments`
   - **Manual Fallback**: Create next `experiments/exp-NNN/results/`, copy `research/method-tree.md` to `method-snapshot.md`, and write `run-meta.yaml` (`exp_id`, `parent_exp`, `run_mode`, `method_version`, `method_snapshot: method-snapshot.md`, `code_git_commit`, `code_git_dirty`, `changed_nodes`, `multi_variable_warning`, `launch_command: ""`, `status: planned`).
2. Save `experiments/exp-NNN/config.yaml` and execute a fast targeted smoke test (shapes, finite loss, non-zero gradients on modified modules); update `run-meta.yaml` to `status: smoke-passed`.

**Completion Criterion**: `experiments/exp-NNN/` created, `config.yaml` written, and smoke test passed.

### Step 5 — Launch Gate (`STOP & CONFIRM`) & Post-Run Archiving
1. **`STOP & CONFIRM` (Launch Gate)**: Present `exp-NNN`, `parent_exp`, `run_mode`, `changed_nodes`, code/config diff summary, smoke test result, and exact launch command. Wait for approval to launch directly or hand off the command.
2. Set `status: running` and `launch_command` in `run-meta.yaml`, append the row to `experiments/index.md`, and update `research/status.md` (safe pause point for long GPU runs).
3. **Post-Run Archiving**: Once finished, archive metrics/logs/plots into `experiments/exp-NNN/results/`, set `status: completed` in `run-meta.yaml`, update `experiments/index.md` and `research/status.md` (<= 50 lines), and recommend `ksks-exp-analyze`.
