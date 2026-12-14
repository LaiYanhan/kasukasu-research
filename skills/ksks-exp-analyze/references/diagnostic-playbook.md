# Three-Layer Experiment Failure Triage & Diagnostic Playbook

Reference diagnostic guide for `ksks-exp-analyze`. Never blame or mutate a theoretical method (`research/method-tree.md`) until Layers 1 and 2 have been audited against concrete code, config, and logs.

---

## 1. Layer 1 — Implementation Fidelity & Bug Audit (Check First!)

Compare `experiments/exp-NNN/method-snapshot.md` and `experiments/exp-NNN/config.yaml` line-by-line against the actual source files listed in `research/experiment-plan.md` (`Node-to-Code Mapping Table`):

1. **Snapshot-to-Code Fidelity**:
   - Does every `Confirmed` `[Selected]` node execute in the forward and backward pass, or is a config flag silently routing execution to a fallback/no-op branch?
   - Do equations, signs (`min` vs `max`), temperature scales, and normalization axes match `method-snapshot.md`?
2. **Gradient & Optimization Integrity**:
   - Check for accidental `.detach()`, `torch.no_grad()`, in-place tensor overwrites, zeroed loss weights, frozen parameter groups, or missing optimizer parameter registration.
   - Check gradient norms, NaN/Inf masking, learning-rate warmup/decay step counters (epoch-based vs step-based mismatch).
3. **Tensor Shape & Masking Bugs**:
   - Silent broadcasting (`(B, 1)` + `(1, B)` -> `(B, B)`), inverted padding/causal masks (`True` vs `False` convention), off-by-one sequence shifts (`s_t` aligned with `s_{t+1}` leaking targets).
4. **Data & Evaluation Pipeline**:
   - Train/val/test split leakage, mismatched normalization statistics at eval time, `model.eval()` forgotten (dropout/BatchNorm active), or metric aggregation bugs (averaging batch means on uneven final batches).

**Rule**: If any bug above explains or corrupts the run, classify as `Implementation-Bug`, mark `exp-NNN` as `status: invalid` in `run-meta.yaml` and `experiments/index.md`, **leave `research/method-tree.md` completely untouched**, and route to `ksks-exp-revise` (`--mode bug-fix`).

---

## 2. Layer 2 — Protocol & Baseline Fairness Audit

If Layer 1 passes cleanly, verify experimental validity before attributing gaps to the method:

1. **Budget & Compute Parity**: Did our method and baselines receive matched gradient steps, total tokens/transitions, parameter capacity, and hyperparameter sanity checks?
2. **Seed & Variance Check**: Is an observed delta within multi-seed noise (`mean +- std`), or driven by a single outlier seed / unstable initialization?
3. **Dataset & Metric Alignment**: Do data preprocessing, tokenization, episode truncation, and evaluation scripts match published baseline protocols in `research/experiment-plan.md`?
4. **Multi-Variable Confounding**: Check `run-meta.yaml` (`changed_nodes` and `multi_variable_warning`). If two or more `M-*` nodes changed simultaneously relative to `parent_exp`, avoid attributing performance shifts to one node without an isolating ablation.

**Rule**: If protocol asymmetry or environment drift invalidates comparison, classify as `Protocol-Mismatch`, document exact alignment fixes in `analysis.md`, **do not mutate `L1`–`L3` mechanisms in `method-tree.md`**, and route to `ksks-exp-revise` (`--mode bug-fix` or `--mode diagnostic`).

---

## 3. Layer 3 — Node-Level Method Decomposition

Only after Layers 1 and 2 pass (or are bounded) may you diagnose methodological behavior across `M-*` nodes:

1. **Intermediate Node Probes**:
   - Map final metric degradation to node-specific signals: representation rank/entropy (`M-encoder`), loss term trajectories and gradient cosine similarity (`M-loss`), retrieval/routing accuracy (`M-router`), value calibration (`M-critic`).
2. **Evaluate `Deferred-To-Exp` Nodes**:
   - Check whether `exp-NNN` measures the metric and threshold specified in `#### Deferred Experimental Criteria` to lock a `[Candidate]` as `[Selected]`.
3. **Separate Ambiguity from Proof**:
   - If logs lack intermediate visibility to tell *which* of two coupled nodes (`M-A` vs `M-B`) failed, classify as `Insufficient-Evidence` and design a cheap, single-variable diagnostic micro-experiment (`run_mode: diagnostic` — e.g., oracle replacement, representation linear probe, or synthetic sanity task).
4. **Prioritize Retained `[Candidate]` Backups & Respect Graveyard**:
   - When a node exhibits a verified `Method-Limitation`, check its existing `[Candidate]` backups and their `Activation Condition` in `research/method-tree.md` first.
   - Cross-check `## Dead-Ends & Rejected Decisions (Graveyard)` so you never recommend a mechanism whose `Failure / Rejection Condition` still applies.

---

## 4. Triage Classification & Routing Matrix

Always present the triage evidence and pause for `STOP & CONFIRM` before writing `method-tree.md` changes:

| Classification | `exp-NNN` Status | Mutate `method-tree.md`? | Required Distillation | Recommended Next Skill |
| :--- | :--- | :--- | :--- | :--- |
| `Implementation-Bug` | Mark `invalid` | **NO (Forbidden)** | Document bug root cause in `analysis.md` | `ksks-exp-revise` (`bug-fix`) |
| `Protocol-Mismatch` | Keep `completed` or `invalid` | **NO** (only `experiment-plan.md` protocol fix) | Record protocol fix in `analysis.md` | `ksks-exp-revise` (`bug-fix` / `diagnostic`) |
| `Insufficient-Evidence` | Keep `completed` | **NO** (wait for probe) | Define exact probe hypothesis in `analysis.md` | `ksks-exp-revise` (`diagnostic`) |
| `Method-Limitation` (`L3`/`L4`) | Keep `completed` | **YES (after user confirm)**: update node + `Experimental Evidence` | Demote failed choice to `[Superseded]` with exact failure regime | `ksks-exp-revise` (`method-revision` or `ablation`) |
| `Method-Limitation` (`L1`/`L2`) | Keep `completed` | **YES (after user confirm)**: mark `Needs-Revision` / update + Graveyard `D-NNN` | Distill overturned mechanism into Graveyard `D-NNN` | Nested `ksks-review` <-> `ksks-revise` (or `ksks-refine`) before `ksks-exp-revise` |
| `Goal-Achieved` | Keep `completed` | Append `Experimental Evidence` to confirmed nodes | Summarize validated boundary conditions | `ksks-exp-revise` (`ablation` verification) or conclude study |

**L0 Boundary Guardrail**: Never alter `research/research-goal.md` inside `ksks-exp-analyze`. If repeated `L1` failures indicate `L0` itself may be infeasible under current constraints, surface an explicit escalation prompt and recommend `ksks-explore` only if the user chooses to re-scope.
