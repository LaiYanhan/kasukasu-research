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

## Zero-Error Startup, Scripts & Optional References

- **Do NOT read `references/*.md` on startup**: The 3-layer failure triage rules, routing matrix, and `analysis.md` schema are inlined below so Turn 1 runs without extra reference reads.
- Bundled scripts:
  - [`scripts/ksks_method_diff.py`](scripts/ksks_method_diff.py) — Deterministic node-level Method Tree diff utility.
  - [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py) — Deterministic Method Tree structural and citation linter.
- Optional deep references (open ONLY for detailed bug/probe checklists; if blocked by a sandbox or symlink boundary, continue directly with the inlined triage rules below without retrying):
  - [`references/diagnostic-playbook.md`](references/diagnostic-playbook.md)
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/method-tree-schema.md`](references/method-tree-schema.md)
- **Zero-Error Workspace Discovery**: List the project root, `experiments/`, and `research/` first before calling `read_file` so missing folders never trigger errors.

---

## Core Governance & Role-Based Access Control (RBAC)

- **Language Mirroring**: Converse and write diagnostic prose in the **researcher's active language**. Keep YAML keys, classifications (`Implementation-Bug` | `Protocol-Mismatch` | `Method-Limitation` | `Insufficient-Evidence` | `Goal-Achieved`), evidence labels (`[Empirical-Fact]` | `[Research-Hypothesis]` | `[Theoretical-Derivation]` | `[Literature-Fact]`), and IDs (`M-*`, `D-NNN`, `exp-NNN`) in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **RBAC**:
  - **Reads** (if present): `experiments/exp-NNN/*`, `experiments/index.md`, `parent_exp/*`, `research/method-tree.md`, `research/experiment-plan.md`, `research/research-goal.md`, `research/status.md`, mapped source code (read-only!).
  - **Writes**:
    - `experiments/exp-NNN/analysis.md`
    - `experiments/exp-NNN/run-meta.yaml` (`status: invalid` ONLY on `Implementation-Bug`)
    - `experiments/index.md` and `research/status.md`
    - `research/method-tree.md` (**ONLY after user confirmation AND ONLY for verified `Method-Limitation`, `Deferred-To-Exp` resolution, or `Goal-Achieved` evidence — NEVER mutate `method-tree.md` on `Implementation-Bug`!**)
  - **Forbidden**: Do NOT edit implementation code (`ksks-exp-revise` owns fixes), modify `research/research-goal.md` (`L0` escalates to `ksks-explore`), or read `research/reviews/archive/*` unless asked.

---

## Execution Workflow

### Step 1 — Non-Failing Lineage Check & `[Empirical-Fact]` Summary
1. List `experiments/`:
   - **Graceful Stage-Mismatch Fast-Path**: If no `experiments/exp-NNN/` exists yet, explain concisely that no formal experiment snapshot is archived yet and recommend `ksks-exp-init` (or offer quick informal feedback on raw metrics pasted in chat without touching `method-tree.md`).
2. Read target `exp-NNN` (`run-meta.yaml`, `config.yaml`, `method-snapshot.md`, `results/*`). If `parent_exp` exists, verify lineage via `ksks_method_diff.py`:
   - **Linux / macOS**: `python3 <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md experiments/<exp-NNN>/method-snapshot.md`
   - **Windows**: `python <this-skill-dir>/scripts/ksks_method_diff.py experiments/<parent-exp>/method-snapshot.md experiments/<exp-NNN>/method-snapshot.md`
   - **Manual Fallback**: Compare `### M-*` blocks directly if shell execution is unavailable.
3. Summarize quantitative `[Empirical-Fact]` results: metrics vs. baselines and `parent_exp`, seed variance, curves, and intermediate node probes.

**Completion Criterion**: Empirical facts and multi-variable attribution state established cleanly.

### Step 2 — Mandatory Three-Layer Failure Triage (In Strict Order!)
Never blame or edit `research/method-tree.md` until Layers 1 and 2 pass:
1. **Layer 1 — Implementation Fidelity & Bug Audit**:
   - Compare source files in `research/experiment-plan.md` (`Node-to-Code Mapping Table`) and `config.yaml` line-by-line against `experiments/exp-NNN/method-snapshot.md`.
   - Check for accidental `.detach()` / `no_grad`, wrong loss sign/scale, inverted padding/causal masks, silent tensor broadcasting, data leakage, forgotten `eval()` mode, or unexecuted branches.
2. **Layer 2 — Protocol & Baseline Fairness Audit**:
   - Check step/token budget parity, seed variance, preprocessing alignment, and multi-variable confounding (`changed_nodes >= 2` in `run-meta.yaml`).
3. **Layer 3 — Node-Level Method Decomposition**:
   - Isolate which `M-ID` fails its expected intermediate behavior, or evaluate `#### Deferred Experimental Criteria` on `Deferred-To-Exp` nodes.
   - If logs cannot isolate which coupled node failed, classify as `Insufficient-Evidence` and design a cheap single-variable `diagnostic` probe.

**Completion Criterion**: Root cause localized to `Implementation-Bug`, `Protocol-Mismatch`, `Insufficient-Evidence`, `Method-Limitation`, or `Goal-Achieved`.

### Step 3 — Classification & `STOP & CONFIRM` Triage Gate
Present your diagnosis (separating `[Empirical-Fact]` from `[Research-Hypothesis]`):
- **`Implementation-Bug`**: Cite exact file/symbol defect; propose marking `exp-NNN` `status: invalid`, keeping `research/method-tree.md` **untouched**, and routing to `ksks-exp-revise` (`bug-fix`).
- **`Protocol-Mismatch`**: Propose protocol alignment fix without altering `method-tree.md`.
- **`Insufficient-Evidence`**: Propose one single-variable diagnostic micro-run (`ksks-exp-revise --mode diagnostic`).
- **`Method-Limitation`**: Check retained `[Candidate]` backups in the culprit `M-ID` first (verifying non-collision with `Graveyard` `D-NNN`) and explain trade-offs.

> **STOP & CONFIRM**: Wait for explicit researcher approval on the classification and next action before mutating `research/method-tree.md` or marking `exp-NNN` `invalid`.

### Step 4 — Write `analysis.md`, Conditional Tree Updates & Routing
1. Write `experiments/exp-NNN/analysis.md` using the canonical template below.
2. Apply confirmed updates:
   - **`Implementation-Bug`**: Set `status: invalid` in `run-meta.yaml` and `experiments/index.md`; **do NOT touch `research/method-tree.md`**.
   - **Confirmed `Method-Limitation` / `Deferred-To-Exp` Resolution**: Append `#### Experimental Evidence`, move failed `[Selected]` choice to `[Superseded]` with exact failure regime, append cross-module dead-ends to `Graveyard` (`D-NNN`), increment `method_version`, and run `ksks_tree_lint.py` (`python3` on Linux/macOS, `python` on Windows; manual 8-point check fallback).
3. Update `experiments/index.md` and `research/status.md` (<= 50 lines).
4. Route: `bug-fix` / `diagnostic` / `L3`–`L4` changes -> `ksks-exp-revise`; `L1`/`L2` mechanism shifts -> nested `ksks-review` <-> `ksks-revise` before `ksks-exp-revise`; `L0` doubts -> explicit escalation prompt for `ksks-explore`.

---

## Inlined Canonical `experiments/exp-NNN/analysis.md` Schema

```markdown
---
exp_id: exp-001
parent_exp: None
method_version: v0.3
classification: Implementation-Bug | Protocol-Mismatch | Method-Limitation | Insufficient-Evidence | Goal-Achieved
recommended_next: ksks-exp-revise
---

# Experiment Diagnostic Analysis — `exp-001`

## 1. Observed Facts
- `[Empirical-Fact]` metrics, variance, curves, and intermediate node diagnostics.

## 2. Three-Layer Failure Triage & Causal Hypotheses
- **Layer 1 — Implementation Fidelity & Bug Audit**: ...
- **Layer 2 — Protocol & Baseline Fairness**: ...
- **Layer 3 — Node-Level Method Decomposition**: ...

## 3. Verified Conclusions
- What is proven vs. still unverified.

## 4. Confirmed Decision & Routing
- User-confirmed action, `method-tree.md` status (updated vs. intentionally untouched), and next `ksks-*` parameters.
```
