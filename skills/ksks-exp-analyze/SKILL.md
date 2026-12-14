---
name: ksks-exp-analyze
description: Diagnose completed experiment results against method-snapshot.md, separate implementation bugs from protocol issues and method limitations, and write experiments/exp-NNN/analysis.md. Use after an exp-NNN run finishes. Do not use for ad-hoc stack-trace fixes.
license: MIT
metadata:
  suite: kasukasu-research
  stage: exp-analyze
  version: "1.0"
---

# `ksks-exp-analyze` — Stage G: Experiment Diagnosis & Revision Triage

Audit a completed experiment (`experiments/exp-NNN/`) against its frozen `method-snapshot.md`, rigorously separate implementation bugs and protocol mismatches from true methodological limitations, produce `experiments/exp-NNN/analysis.md`, and decide the next controlled action with the researcher.

## Bundled References & Scripts

- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, 4-way evidence labeling, L0 research boundary protection, and Graveyard discipline.
- [`references/method-tree-schema.md`](references/method-tree-schema.md) — Canonical `research/method-tree.md` schema, `[Superseded]` rules, `Experimental Evidence`, and Graveyard table.
- [`references/diagnostic-playbook.md`](references/diagnostic-playbook.md) — Mandatory 3-layer failure triage playbook (`Implementation-Bug` vs `Protocol-Mismatch` vs `Method-Limitation` vs `Insufficient-Evidence`) and routing matrix.
- [`scripts/ksks_method_diff.py`](scripts/ksks_method_diff.py) — Deterministic node-level Method Tree diff utility.
- [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) — Deterministic Method Tree structural and citation linter.

---

## Language Mirroring & File Hygiene

- Converse and write diagnostic explanations in the **researcher's active language**.
- Keep YAML frontmatter keys, classification tokens (`Implementation-Bug`, `Protocol-Mismatch`, `Method-Limitation`, `Insufficient-Evidence`, `Goal-Achieved`), evidence labels (`[Empirical-Fact]`, `[Research-Hypothesis]`, `[Theoretical-Derivation]`, `[Literature-Fact]`), `M-*` / `D-NNN` / `exp-NNN` IDs, and `run-meta.yaml` statuses in **canonical ASCII**.
- Save all files in **UTF-8 without BOM**, **LF (`\n`)**, with **POSIX (`/`)** paths.

---

## Role-Based Access Control (RBAC)

- **Reads**:
  - `experiments/exp-NNN/*` (`run-meta.yaml`, `method-snapshot.md`, `config.yaml`, `results/*`)
  - `experiments/index.md` and `parent_exp` artifacts (if `parent_exp != None`)
  - `research/method-tree.md`, `research/experiment-plan.md`, `research/research-goal.md`, `research/status.md`
  - Relevant codebase modules mapped in `research/experiment-plan.md` (read-only code inspection!)
- **Writes**:
  - `experiments/exp-NNN/analysis.md`
  - `experiments/exp-NNN/run-meta.yaml` (status update to `invalid` ONLY when classified `Implementation-Bug`)
  - `experiments/index.md`
  - `research/method-tree.md` (**ONLY after user confirmation AND ONLY for verified `Method-Limitation`, `Deferred-To-Exp` resolution, or `Goal-Achieved` evidence** — NEVER mutate `method-tree.md` on `Implementation-Bug`!)
  - `research/status.md`
- **Forbidden**:
  - Do NOT edit implementation source code (`ksks-exp-revise` performs controlled code fixes).
  - Do NOT modify `research/research-goal.md` (Invariant 8: failed runs never silently alter `L0` goals; escalate explicitly if `L0` feasibility is in doubt).
  - Do NOT read `research/reviews/archive/*` unless explicitly requested.

---

## Execution Workflow

### Step 1 — Lineage Check & `[Empirical-Fact]` Summary
1. Identify the target `exp-NNN` (latest completed run in `experiments/index.md` unless specified by user) and inspect `run-meta.yaml`, `config.yaml`, `method-snapshot.md`, and `results/*`.
2. If `parent_exp` exists, optionally run `ksks_method_diff.py` to confirm exact methodological lineage and check `multi_variable_warning`:
   - **Linux / macOS**:
     ```bash
     python3 <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md experiments/<exp-NNN>/method-snapshot.md
     ```
   - **Windows**:
     ```powershell
     python <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md experiments/<exp-NNN>/method-snapshot.md
     ```
   - **Manual Sandbox Fallback**: Compare `### M-*` blocks between both snapshots directly if shell execution is unavailable.
3. Present a concise quantitative summary labeled `[Empirical-Fact]`: primary metrics vs. baselines and `parent_exp`, seed mean/variance, training curves, and logged intermediate node probes.

**Completion Criterion**: Empirical facts and multi-variable attribution context established without speculation.

### Step 2 — Three-Layer Failure Triage (`references/diagnostic-playbook.md`)
Read [`references/diagnostic-playbook.md`](references/diagnostic-playbook.md) and execute all three audit layers in strict order:
1. **Layer 1 — Implementation Fidelity & Bug Audit**:
   - Inspect the source files in `research/experiment-plan.md` (`Node-to-Code Mapping Table`) and `config.yaml` against `experiments/exp-NNN/method-snapshot.md`.
   - Check for detached gradients (`.detach()`, `no_grad`), wrong loss sign/scale, inverted masks, broadcasting bugs, data leakage, missing `eval()` mode, or unexecuted branches.
2. **Layer 2 — Protocol & Baseline Fairness Audit**:
   - Check gradient-step/token budget parity, seed variance, preprocessing alignment, and multi-variable confounding (`changed_nodes >= 2`).
3. **Layer 3 — Node-Level Method Decomposition** (only after Layers 1 & 2 pass):
   - Isolate which specific `M-ID` fails its expected intermediate behavior, or evaluate `#### Deferred Experimental Criteria` for `Deferred-To-Exp` nodes.
   - Check whether logs are sufficient to prove the culprit node (`Method-Limitation`) or require a cheap isolating probe (`Insufficient-Evidence`).

**Completion Criterion**: Root cause localized to Layer 1 (`Implementation-Bug`), Layer 2 (`Protocol-Mismatch`), Layer 3 (`Method-Limitation` / `Insufficient-Evidence`), or `Goal-Achieved`.

### Step 3 — Classification & `STOP & CONFIRM` Triage Gate
Present your structured diagnosis (strictly separating `[Empirical-Fact]` from `[Research-Hypothesis]`) and proposed classification:
- **If `Implementation-Bug`**: Show exact file/line defect causing discrepancy from `method-snapshot.md`. Propose marking `exp-NNN` as `status: invalid`, keeping `research/method-tree.md` **completely untouched**, and routing to `ksks-exp-revise` (`bug-fix` mode).
- **If `Protocol-Mismatch`**: Specify protocol alignment fix without altering `method-tree.md`.
- **If `Insufficient-Evidence`**: Propose one cheap, single-variable diagnostic micro-experiment (`ksks-exp-revise` in `diagnostic` mode) before mutating `method-tree.md`.
- **If `Method-Limitation`**:
  - Check existing `[Candidate]` backups in the culprit `M-ID` first and verify non-collision with `Graveyard` `D-NNN` entries.
  - Explain trade-offs of activating a backup `[Candidate]` vs. introducing a new candidate (one node decision cluster per turn).

> **STOP & CONFIRM**: Wait for explicit researcher confirmation on the triage classification and next action before mutating `research/method-tree.md` or marking a run `invalid`.

**Completion Criterion**: Researcher confirms classification and revision plan.

### Step 4 — Persist `analysis.md`, Conditional Tree Updates & Routing
1. Write `experiments/exp-NNN/analysis.md` with YAML frontmatter (`exp_id`, `parent_exp`, `method_version`, `classification`, `recommended_next`) and four required sections:
   - `## 1. Observed Facts` (`[Empirical-Fact]` metrics, variance, and intermediate diagnostics)
   - `## 2. Three-Layer Failure Triage & Causal Hypotheses` (Layer 1 Code/Config Audit, Layer 2 Protocol Fairness, Layer 3 Node Decomposition)
   - `## 3. Verified Conclusions` (what is proven vs. still unverified)
   - `## 4. Confirmed Decision & Routing` (user-confirmed action and exact next `ksks-*` parameters)
2. Apply classification-specific updates:
   - **`Implementation-Bug`**: Update `experiments/exp-NNN/run-meta.yaml` to `status: invalid`, mark `invalid` in `experiments/index.md`, and **verify `research/method-tree.md` was NOT modified**.
   - **Confirmed `Method-Limitation` / `Deferred-To-Exp` Resolution**:
     - Update `research/method-tree.md`: append concise factual outcome under `#### Experimental Evidence`, transition failed `[Selected]` choice to `[Superseded]` with exact empirical failure regime, append cross-module lessons to `## Dead-Ends & Rejected Decisions (Graveyard)` (`D-NNN`), and increment `method_version`.
     - Run `ksks_tree_lint.py`:
       - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
       - **Windows**: `python <this-skill-dir>/scripts/ksks_tree_lint.py research/method-tree.md --literature research/literature/index.md`
       - **Manual Fallback**: Verify all 8 checks in `references/method-tree-schema.md`.
3. Update `experiments/index.md` and `research/status.md` (<= 50 lines).
4. **Next-Skill Routing**:
   - `Implementation-Bug`, `Protocol-Mismatch`, `Insufficient-Evidence` (`diagnostic`), or confirmed `L3`/`L4` updates -> Recommend `ksks-exp-revise`.
   - Major `L1`/`L2` core mechanism shifts -> Recommend running the nested theory loop (`ksks-review` <-> `ksks-revise`) before `ksks-exp-revise`.
   - `L0` feasibility doubted -> Surface explicit escalation prompt for `ksks-explore`.
