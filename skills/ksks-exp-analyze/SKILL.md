---
name: ksks-exp-analyze
description: Diagnose completed experiment results against method-snapshot.md, separate implementation bugs from evaluation issues and method limitations, and write experiments/exp-NNN/analysis.md. Use after an exp-NNN run finishes. Do not use for ad-hoc stack-trace fixes.
license: MIT
metadata:
  suite: kasukasu-research
  stage: exp-analyze
  version: "1.0"
---

# `ksks-exp-analyze` — Experiment Failure Triage & Diagnostic Analysis

Audit a completed experiment (`experiments/exp-NNN/`) against its frozen `method-snapshot.md`, separate implementation bugs and evaluation mismatches from genuine method limitations, write `experiments/exp-NNN/analysis.md`, and agree on the next step with the researcher.

## Zero-Error Startup, Scripts & File Boundaries

- **Do NOT read `references/*.md` on startup**: All 3-layer triage rules and the `analysis.md` schema are inlined below. (Optional deep references [`references/diagnostic-playbook.md`](references/diagnostic-playbook.md), [`references/research-protocol.md`](references/research-protocol.md), and [`references/method-tree-schema.md`](references/method-tree-schema.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- Bundled scripts: [`scripts/ksks_method_diff.py`](scripts/ksks_method_diff.py) and [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py).
- **Zero-Error Workspace Discovery**: Check project root, `experiments/`, and `research/` first before calling `read_file`.
- **Write Scope**: Write `experiments/exp-NNN/analysis.md`, `experiments/index.md`, `research/status.md`, `experiments/exp-NNN/run-meta.yaml` (`status: invalid` ONLY when a code bug invalidated the run), and `research/method-tree.md` (**ONLY after user confirmation for verified method findings — never touch `method-tree.md` when the failure was an implementation bug**). Never edit code or `research-goal.md`; never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Clear Scientific Diagnosis — Zero Internal Jargon in Chat**:
   - Converse in the **researcher's active language**.
   - Keep schema tokens (`L0`–`L4`, `[Empirical-Fact]`, `[Research-Hypothesis]`, `Graveyard`, `STOP & CONFIRM`) **inside saved files only**. In chat, distinguish observed metrics from causal hypotheses in natural academic prose (*"从日志曲线看……"*, *"检查代码后发现……"*, *"一个待验证的推测是……"*).
2. **Silent Bookkeeping**:
   - Run `ksks_method_diff.py` / `ksks_tree_lint.py` and update `experiments/index.md` / `status.md` **silently** without narrating routine file updates.

---

## Execution Workflow

### Step 1 — Silent Lineage Check & Quantitative Summary
1. Check `experiments/`:
   - If no `experiments/exp-NNN/` exists yet, offer quick feedback on whatever metrics the user pasted in chat (without editing `method-tree.md`) and point to `ksks-exp-init` for setting up formal tracked runs.
2. Silently inspect `exp-NNN` (`run-meta.yaml`, `config.yaml`, `method-snapshot.md`, `results/*`) and, if `parent_exp` exists, check `ksks_method_diff.py` against `<parent-exp>/method-snapshot.md` (`python3` on Linux/macOS, `python` on Windows; manual block diff if sandboxed).
3. Summarize the factual outcomes concisely: primary metrics vs. baselines and `parent_exp`, multi-seed variance, learning curves, and intermediate module diagnostics.

### Step 2 — Three-Layer Triage (Always Check Code & Protocol Before Blaming the Method!)
1. **Code & Config Fidelity Check**:
   - Compare actual source files mapped in `research/experiment-plan.md` and `config.yaml` against `experiments/exp-NNN/method-snapshot.md`.
   - Look for detached gradients (`.detach()`, `no_grad`), wrong loss sign/scale, inverted masks, silent tensor broadcasting, data leakage, forgotten `eval()` mode, or dead config branches.
2. **Evaluation & Baseline Fairness Check**:
   - Check update-step/token budget parity, seed noise, preprocessing consistency, and whether multiple modules changed simultaneously (`multi_variable_warning: true`).
3. **Module-Level Method Diagnosis** (only after code and fairness checks pass):
   - Pinpoint which module (`M-*`) underperforms its expected intermediate behavior, or evaluate thresholds on `Deferred-To-Exp` modules.
   - If current logs cannot tell *which* coupled module caused the issue, propose one cheap, single-variable diagnostic probe instead of guessing.

### Step 3 — Discuss Findings & Confirm Next Decision
Present your diagnosis clearly and wait for the researcher's confirmation:
- **Code Bug (`Implementation-Bug` on disk)**: Point to the exact file/line bug; propose marking `exp-NNN` `invalid`, leaving `research/method-tree.md` untouched, and fixing the bug via `ksks-exp-revise`.
- **Protocol / Fairness Issue (`Protocol-Mismatch` on disk)**: Propose aligning the evaluation setup without changing the method design.
- **Ambiguous Signal (`Insufficient-Evidence` on disk)**: Propose a fast diagnostic micro-experiment (`ksks-exp-revise`).
- **Genuine Method Limitation (`Method-Limitation` on disk)**: Check existing backup `[Candidate]` options in that module first (avoiding anything already ruled out in `Graveyard`) and discuss trade-offs with the user before changing `method-tree.md`.

### Step 4 — Save `analysis.md`, Apply Confirmed Updates & Route
1. Write `experiments/exp-NNN/analysis.md` (schema below) and silently update `experiments/index.md` and `research/status.md` (<= 50 lines).
2. If classified `Implementation-Bug`, set `status: invalid` in `run-meta.yaml` and verify `research/method-tree.md` is untouched.
3. If the user confirmed a method update, update `research/method-tree.md` (record empirical outcome under `#### Experimental Evidence`, move replaced `[Selected]` option to `[Superseded]` with its exact empirical failure condition, add cross-module lessons to `Graveyard` `D-NNN`, increment `method_version`), and silently run `ksks_tree_lint.py`.
4. Suggest `ksks-exp-revise` for bug fixes, diagnostic probes, or local module updates; if the core method architecture changed substantially, suggest a quick `ksks-review` -> `ksks-revise` pass before the next run. (Never alter `research-goal.md` here; ask explicitly before revisiting the overall research goal in `ksks-explore`.)

---

## Canonical On-Disk `experiments/exp-NNN/analysis.md` Schema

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
- Quantitative metrics, variance, curves, and intermediate diagnostics.

## 2. Three-Layer Failure Triage & Causal Hypotheses
- **Layer 1 — Implementation Fidelity & Bug Audit**: ...
- **Layer 2 — Protocol & Baseline Fairness**: ...
- **Layer 3 — Node-Level Method Decomposition**: ...

## 3. Verified Conclusions
- What is proven vs. still unverified.

## 4. Confirmed Decision & Routing
- User-confirmed action, `method-tree.md` status (updated vs. untouched), and next `ksks-*` parameters.
```
