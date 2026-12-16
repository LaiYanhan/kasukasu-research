<!-- GENERATED FROM shared/references/artifact-schemas.md — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py -->

# Canonical Research & Experiment Artifact Schemas

Templates and structural contracts for persistent workspace files outside `research/method-tree.md`. Keep all YAML keys, section headings, ID tokens, and status enums in exact ASCII; write prose in the user's active language; save in UTF-8 LF with POSIX `/` paths.

---

## 1. Session Dashboard (`research/status.md`, <= 50 Lines)

Updated at the end of every write-capable skill turn so any fresh session or agent immediately sees project state without loading cold files.

```markdown
# Research Status Dashboard

- **Last Updated**: 2026-12-14 (`ksks-refine`)
- **Current Stage**: Stage C — Node Refinement
- **Goal Status**: Confirmed (`research/research-goal.md`)
- **Method Version**: `v0.3` (`research/method-tree.md`)
- **Node Summary**: 4 Confirmed, 1 Deferred-To-Exp, 2 Draft, 0 Needs-Revision
- **Active Review**: Round 1 (`0` Open, `3` Resolved in `research/review.md`)
- **Latest Experiment**: `exp-001` (`completed` — see `experiments/exp-001/analysis.md`)
- **Learning & Knowledge**: `1` Open study item (`research/learning/index.md`), `4` notes (`research/knowledge/index.md`), `1` Open takeaway (`research/knowledge/insights.md`)
- **Active Blockers**:
  - `M-3.2` loss weighting still in `Draft`.
- **Recommended Next Skill**: `ksks-refine` (finish `M-3.2`) or `ksks-review` (full theoretical audit).
```

---

## 2. Research Goal (`research/research-goal.md`)

Contains **six fixed sections**. Section 1 is strictly **append-only** — never overwrite or paraphrase away the user's raw initial idea.

```markdown
---
status: Draft | Confirmed
last_updated: 2026-12-14
last_updated_by: ksks-explore
---

# Research Goal

## 1. Original Idea (Append-Only)
- [2026-12-14] <Exact verbatim user prompt or initial raw research idea>

## 2. Confirmed Research Goal (L0)
- **Problem Statement**: ...
- **Target Gap in Literature**: ...
- **Core Research Question**: ...
- **Success Definition**: ...

## 3. Scope & Explicit Non-Goals
- **In Scope**: ...
- **Explicit Non-Goals**: ...

## 4. Constraints
- **Compute & Hardware**: ...
- **Data / Environment**: ...
- **Target Benchmarks / Baselines**: ...

## 5. Open Questions
- ...

## 6. Goal Evolution Log
- `2026-12-14` (`ksks-explore`): Initial L0 goal scoped and confirmed with user.
```

### 2.1 Cross-Model Direction Discussion (`research/discussion.md`)

Created and updated by `ksks-explore` when a second model critiques `research/research-goal.md` and debates interactively with the researcher (leaving `research-goal.md` untouched until the primary model and researcher adjudicate the open points).

```markdown
---
target: research/research-goal.md
status: Open | Resolved
last_updated: 2026-12-14
---

# Cross-Model Direction Discussion

## 1. Clarified & Defended Points
- **<Topic>**: <Critique raised -> User's defense/clarification -> Settled boundary>

## 2. Contested Points (Unresolved Disagreements)
- **<Topic>**:
  - Critique: ...
  - User Defense: ...
  - Remaining Gap: ...

## 3. Open Hard Questions
- **<Topic>**: <Shared bottleneck to resolve in research-goal.md or carry into ksks-design>
```

---

## 3. Literature Index & Reading Notes (`research/literature/`)

### 3.1 `research/literature/index.md`

```markdown
# Literature Index

| ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P001 | 2023 | Decision Transformer Survey / Paper Title | https://arxiv.org/abs/xxxx.xxxxx | `Verified-FullText` | Shows return-conditioned policies degrade under stochastic transitions | `L0`, `M-1` | `research/literature/papers/P001.pdf` |
| P002 | 2024 | Example Memory Lead [UNVERIFIED] | `Unverified` | `Unverified-Memory` | [UNVERIFIED] Possible contrastive world-model baseline to verify | `M-2.1` | `-` |
```

**Verification Tier Enum**:
- `Verified-FullText`
- `Verified-Abstract`
- `Verified-Metadata`
- `Unverified-Memory` (MUST include `[UNVERIFIED]` marker; forbidden as sole evidence for `[Selected]` choices or `Blocker` / `Proven-Error` claims)

### 3.2 `research/literature/notes/P001-<short-slug>.md` (Human-First Paper Notes)
Written and incrementally enriched by `ksks-learn` or `ksks-digest` (see Section 7.2 for the human-first deductive note style — no rigid meta-headings; follow problem motivation & evolution chain -> equations with symbol definitions and inline assumption notes -> concrete practical failure modes & open questions).

---

## 4. Active Review & Cold Archive (`research/review.md` & `research/reviews/archive/review-NNN.md`)

`research/review.md` holds ONLY the latest active round. Prior closed rounds are rotated to `research/reviews/archive/review-NNN.md` via `ksks_review_rotate.py`. Issue IDs (`R-001`, `R-002`, ...) increase monotonically across rounds and never reset to `R-001`.

```markdown
---
review_round: 2
target_method_version: v0.4
created_at: 2026-12-14
reviewer_skill: ksks-review
next_issue_id: R-006
---

# Theoretical & Feasibility Review — Round 2

## Executive Summary
- **Target Method Version**: `v0.4`
- **Issue Counts**: `1` Blocker, `1` Major, `0` Minor, `0` Suggestion
- **Readiness Verdict**: Needs revision on `M-3.2` before experiment launch.

## R-004
- **Node**: `M-3.2`
- **Dimension**: Trainability
- **Severity**: Blocker
- **Evidence Type**: Proven-Error
- **Estimated Impact Layer**: L3
- **Issue**: Concise one-sentence problem statement.
- **Justification**: `[Theoretical-Derivation]` / `[Literature-Fact]` citing `Pxxx` (`Verified-FullText`) or explicit gradient derivation.
- **Blast Radius**: `M-3.2`, `M-2.1`
- **Candidate Remedies**:
  1. Option A ...
  2. Option B ...
- **Suggested Verification**: Analytical check or toy diagnostic test.
- **Status**: Open
- **Resolution Note**: Pending `ksks-revise`.
```

**Allowed Enums in Review Issue Blocks**:
- `Dimension`: `Goal-Alignment` | `Novelty-Overlap` | `Mathematical-Soundness` | `Module-Compatibility` | `Trainability` | `Engineering-Feasibility` | `Experimental-Testability`
- `Severity`: `Blocker` | `Major` | `Minor` | `Suggestion`
- `Evidence Type`: `Proven-Error` | `Grounded-Risk` | `Testable-Hypothesis`
- `Estimated Impact Layer`: `L0` | `L1` | `L2` | `L3` | `L4`
- `Status`: `Open` | `Accepted` | `Partially-Accepted` | `Rejected` | `Deferred-To-Exp`

---

## 5. Experiment Plan (`research/experiment-plan.md`)

Created during `ksks-exp-init` (Phases F1–F2) and kept synchronized by `ksks-exp-revise`.

```markdown
---
target_method_version: v0.4
last_updated: 2026-12-14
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
| ... | Primary comparison | Official repo URL / local path | Matched parameter count & update steps |

## 3. Datasets, Metrics & Fixed Controls
- **Datasets & Splits**: ...
- **Evaluation Metrics**: ...
- **Fixed Seeds & Controls**: ...

## 4. Compute Budget & Runtime Environment
- **Hardware / GPU**: ...
- **Estimated Wall-Clock per Run**: ...
- **Smoke Test Command**: ...
- **Formal Launch Command Template**: ...

## 5. Node-to-Code Mapping Table
| Node ID | Selected | Code File & Symbol | Config Key |
| :--- | :--- | :--- | :--- |
| `M-2.1` | `GRU` | `src/models/encoder.py::GRUTrajectoryEncoder` | `model.encoder.type=gru` |
| `M-3.1` | `InfoNCE` | `src/losses/contrastive.py::info_nce_loss` | `loss.contrastive_weight` |
```

---

## 6. Experiment Ledger & Per-Run Artifacts (`experiments/`)

### 6.1 `experiments/index.md`

```markdown
# Experiment Ledger

| Exp ID | Parent Exp | Mode | Method Version | Changed Nodes | Status | Primary Metrics | One-Line Takeaway |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `exp-001` | `None` | `init` | `v0.4` | `All (init)` | `completed` | `Acc: 78.4 +- 0.6` | Baseline pipeline verified; long-horizon tail underperforms |
| `exp-002` | `exp-001` | `bug-fix` | `v0.4` | `None` | `running` | `Pending` | Fixed detached attention mask in `encoder.py` |
```

### 6.2 `experiments/exp-NNN/run-meta.yaml`

Generated deterministically by `ksks_exp_snapshot.py`:

```yaml
exp_id: exp-002
parent_exp: exp-001
run_mode: method-revision
method_version: v0.5
method_snapshot: method-snapshot.md
created_at: "2026-12-14T14:30:00Z"
code_git_commit: "a1b2c3d4e5f6"
code_git_dirty: false
changed_nodes:
  - "M-2.1"
multi_variable_warning: false
launch_command: ""
status: planned
```

Allowed `run_mode` values: `init` | `method-revision` | `bug-fix` | `diagnostic` | `ablation`.
Allowed `status` values: `planned` | `smoke-passed` | `running` | `completed` | `invalid`.

### 6.3 `experiments/exp-NNN/analysis.md`

Produced by `ksks-exp-analyze`:

```markdown
---
exp_id: exp-001
parent_exp: None
method_version: v0.4
classification: Implementation-Bug | Protocol-Mismatch | Method-Limitation | Insufficient-Evidence | Goal-Achieved
recommended_next: ksks-exp-revise
---

# Experiment Diagnostic Analysis — `exp-001`

## 1. Observed Facts (`[Empirical-Fact]`)
- Quantitative metrics vs. baselines and `parent_exp`, seed variance, training dynamics, and intermediate node diagnostics.

## 2. Three-Layer Failure Triage & Causal Hypotheses
- **Layer 1 — Implementation Fidelity & Bug Audit**: Code/config match check against `method-snapshot.md`.
- **Layer 2 — Protocol & Baseline Fairness**: Data split, seed, evaluation metric, and compute budget parity check.
- **Layer 3 — Node-Level Method Decomposition**: Per-node (`M-*`) behavior inspection (`[Research-Hypothesis]` vs `[Empirical-Fact]`).

## 3. Verified Conclusions
- Clear statement of what is proven vs. still unverified.

## 4. Confirmed Decision & Routing
- User-confirmed action, any `method-tree.md` / Graveyard updates (or explicit note that `method-tree.md` was kept untouched for `Implementation-Bug`), and next `ksks-*` skill parameters.
```

---

## 7. Academic Knowledge Vault & Research Takeaways (`research/knowledge/`)

Permanent, human-friendly study assets built incrementally during `ksks-learn` or curated via `ksks-digest`, plus plain-language takeaways (`insights.md`) synthesized by `ksks-digest` to feed back into main-line research stages.

### 7.1 `research/knowledge/index.md` (Unified Asset Catalog)

Indexes both cross-paper concept notes (`research/knowledge/concepts/K-NNN-*.md`) and deep paper notes (`research/literature/notes/Pxxx-*.md`):

```markdown
# Knowledge Library

| ID | Kind | Title | Core Summary | Related Sources | File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `K-001` | `Concept` | RLHF 偏好建模与 PEBBLE 预探索 | 从传统 RL 奖励作弊演进到二选一 Bradley-Terry 偏好模型，再用状态熵预探索与 off-policy 重标记解决冷启动垃圾轨迹 | `P001`, `P002` | `research/knowledge/concepts/K-001-rlhf-pebble.md` |
| `P010` | `Paper` | OpenVLA: 开源 7B 离散动作 VLA 基线 | DINOv2+SigLIP 双视觉特征拼接 Llama-2，按分位数做 256-bin 逐维动作预测，必须解冻视觉编码器微调 | `P010` | `research/literature/notes/P010-openvla.md` |
```

### 7.2 Deductive Note Style (`research/knowledge/concepts/K-NNN-<slug>.md` & `research/literature/notes/Pxxx-<slug>.md`)

**CRITICAL — Write for Human Reading Comfort (Zero Cookie-Cutter Meta-Headings!)**:
Do NOT use rigid form-like headings (*"1. Intuitive Analogy / 2. Formal Essence / 3. Pitfalls / 4. Project Mapping"*). Instead, write like a sharp researcher's personal notebook following the natural causal flow of the topic itself, placing short topic headings **only** where the subject naturally shifts:

```markdown
---
id: K-001
title: 从偏好强化学习（RLHF）到 PEBBLE
tags: [rlhf, preference-learning, exploration]
sources: ["P001", "P002"]
updated: 2026-12-16
---

# 从偏好强化学习（RLHF）到 PEBBLE

传统 RL：人工设计的 Reward 容易被钻空子（例如机器人为了不摔倒选择永远躺着）
  ↓
模仿学习：人类很难直接操控示范非人形态机器人
  ↓
实时人类反馈：人类不可能在训练时每一步都盯着打分
  ↓
RLHF：不让人类打绝对分数，只对两段短视频做“二选一”偏好对比，拟合一个奖励模型 $\hat{r}_\psi$，再让策略 $\pi_\theta$ 自己和环境交互。

```text
  人类标注者 ──(给短视频对标偏好 σ¹ ≻ σ²)──▶ [偏好数据库 D & 奖励模型 r̂_ψ]
                                                  ▲               │
                                        (挑选不确定片段对)   (提供伪即时奖励)
                                                  │               ▼
                轨迹缓冲区 ◀────── τ ────── [策略 π_θ (TRPO / SAC)]
```

## 如何定义偏好与 Bradley-Terry 模型

轨迹片段：
$$\sigma = ((o_0, a_0), (o_1, a_1), \dots, (o_{k-1}, a_{k-1})) \in (\mathcal{O} \times \mathcal{A})^k$$
- $o_t \in \mathcal{O}$：第 $t$ 步的环境观测
- $a_t \in \mathcal{A}$：第 $t$ 步执行的连续动作

$\sigma^1 \succ \sigma^2$ 表示人类判定片段 $\sigma^1$ 优于 $\sigma^2$，标注记作分布 $\mu \in \Delta^1$（$\sigma^1$ 严格更好则 $\mu=(1,0)$；一样好则 $\mu=(0.5,0.5)$；无法判断则丢弃）。

假设人类心中存在一个隐式回报 $R(\sigma) = \sum_{t=0}^{k-1} \hat{r}_\psi(o_t, a_t)$，人类选 $\sigma^1$ 的概率服从玻尔兹曼分布：
$$\hat{P}[\sigma^1 \succ \sigma^2] = \frac{e^{R(\sigma^1)}}{e^{R(\sigma^1)} + e^{R(\sigma^2)}} = \text{sigmoid}\!\left(\sum_{t=0}^{k-1}\hat{r}_\psi(o_t^1, a_t^1) - \sum_{t=0}^{k-1}\hat{r}_\psi(o_t^2, a_t^2)\right)$$
> 注：这里隐含了**时间无偏假定**（没有乘折扣因子 $\gamma$）——人类看 1~2 秒短视频片段时，并不会觉得 0.2 秒前的动作比 0.2 秒后的动作更重要。

用交叉熵拟合 $\hat{r}_\psi$ 时，真实人类可能乱猜或手滑误判，普通交叉熵会给出极大梯度惩罚导致崩溃，因此加平滑修正项（假设人类有 $\varepsilon = 0.1$ 即 10% 概率乱猜，对应均匀项 $0.5$）：
$$\tilde{P}[\sigma^1 \succ \sigma^2] = (1 - \varepsilon)\hat{P}[\sigma^1 \succ \sigma^2] + \varepsilon \cdot 0.5$$

但是，在实现过程中会遇到以下问题：
1. **分布偏移与奖励幻觉**：策略探索出从未见过的奇怪轨迹时，$\hat{r}_\psi$ 可能胡乱给极高分，导致策略卡死在局部怪异动作。
2. **长程任务不可靠**：1.5 秒短视频只能看清短视动作；遇到“去厨房拿苹果再放进冰箱”这种长程任务，片段对比很难传递全局目标一致性（注意：哪怕奖励标注者全知全能，只看局部短片段也绕不开这个问题，后续需要继续探讨层次化信号）。
```

### 7.3 `research/knowledge/insights.md` (Research Takeaways Synthesized by `ksks-digest`)

Plain-language takeaways synthesized across notes by `ksks-digest` so main-line skills (`ksks-explore`, `ksks-design`, `ksks-refine`, `ksks-revise`, `ksks-exp-init`) pick them up automatically:

```markdown
# Research Takeaways from Study

## I-001: OpenVLA 视觉编码器微调对对比实验公平性的要求
- **Status**: Open
- **From Notes**: `P010`, `K-002`
- **Relevant To**: 实验基线设置与动作语法解码头微调方案
- **Takeaway**: OpenVLA 实验证实冻住视觉编码器会严重损失机械臂抓取定位精度。后续在 6×3090 上对比扁平动作基线与动作文法模型时，两边必须保持完全一致的视觉端微调设置，否则没法判断效果提升是不是来自语法结构本身。
```
Allowed `Status` values: `Open` | `Applied` | `Dismissed`.

---

## 8. Learning Queue (`research/learning/`)

Lightweight study to-do list written mid-conversation by `ksks-mark` and closed by `ksks-learn` once understood and recorded into `research/knowledge/` or `research/literature/notes/`. Item IDs (`L-001`, `L-002`, ...) increase monotonically.

### 8.1 `research/learning/index.md`

```markdown
# Learning Queue

| ID | Type | Title | Related Papers | Linked Notes | Status | File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L-001` | `Concept` | 条件概率文法（Contextual PCFG）与视觉闭环解码分工 | `P002`, `P013` | `K-001` | `Closed` | `research/learning/items/L-001-contextual-pcfg.md` |
| `L-002` | `Paper` | OpenVLA 离散动作分词与双视觉特征拼接 | `P010` | `P010` | `In-Progress` | `research/learning/items/L-002-openvla.md` |
```
Allowed `Type`: `Concept` | `Paper`. Allowed `Status`: `Open` | `In-Progress` | `Closed`.

### 8.2 `research/learning/items/L-NNN-<short-slug>.md`

```markdown
---
id: L-002
type: Paper
status: In-Progress
created_at: 2026-12-16
closed_at: ""
linked_papers: ["P010"]
linked_notes: ["P010"]
---

# L-002: OpenVLA 离散动作分词与双视觉特征拼接

当时为什么记下这个问题：
讨论基线架构时，还不清楚 OpenVLA 是怎么把 7 维连续机械臂动作变成词表 Token 的，也不清楚替换成动作语法头时该接在哪一层后面。

要搞懂的具体问题：
- [x] Q1: 7 维连续动作具体怎么离散化成 256 个词表 Token 并算交叉熵损失？
- [ ] Q2: DINOv2 和 SigLIP 两个视觉特征怎么拼起来喂给 Llama-2，微调时改哪几层？

参考资料：
- `P010`: *OpenVLA: An Open-Source Vision-Language-Action Model*（本地全文：`research/literature/OpenVLA.pdf`）
```
