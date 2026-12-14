# KasuKasu Research (`kasukasu-research`) — 完整技术规范

**[English](DESIGN.md) | [简体中文](DESIGN.zh-CN.md)**

- **版本**：v1.0-Final
- **技能前缀**：`ksks-*`（8 个独立技能）
- **目标平台**：OpenAI Codex（IDE 插件与 CLI）、OMP / Oh My Pi（CLI）、Google Antigravity CLI（`agy`）
- **目标操作系统**：Windows 与 Linux（跨平台同步科研工作流）
- **安装作用域**：默认全局用户级安装（可选项目级本地安装）
- **规范遵循**：Agent Skills 开放规范（`agentskills.io`）——自包含技能目录（`SKILL.md`、`references/`、`scripts/`），仅依赖 Python 3.9+ 标准库。

---

## 1. 架构概览与核心范式

### 1.1 人机协同科研范式
- **研究者（人类）** 掌握研究方向、创新点立意、技术决策、阶段推进与停止标准。
- **Agent** 负责文献调研、候选方案发掘、理论审计、忠实工程实现与结构化实验诊断。
- **持久化状态** 独占式地保存在用户科研仓库内的纯文本 Markdown + YAML 文件（`research/` 与 `experiments/`）中，支持跨会话、跨模型、跨操作系统（Windows/Linux）以及跨 Agent（Codex/OMP/Antigravity）无缝切换。

### 1.2 明确的非目标（v1.0）
- 不涉及论文撰写、LaTeX 排版或投稿润色。
- 不支持无人值守的自主科研循环、全自动创新点生成或无监督超参数扫描。
- 不设置总控编排技能、数据库、后台守护进程或模型锁定。

### 1.3 系统拓扑与嵌套双循环

```text
[准备阶段]
  (A) ksks-explore  ──▶  (B) ksks-design  ──▶  (C) ksks-refine
   目标定界与文献摸底     方法主干 (L1/L2)      节点精炼与候选对比
                                                        │
                    ┌───────────────────────────────────┘
                    ▼
[理论循环]      (D) ksks-review  ◀──────────────▶  (E) ksks-revise
                只读独立审计                        最小冲击修订 +
                (热 review.md + 冷归档)             失败路线蒸馏
                    │
                    ▼ (用户确认进入实验阶段)
[实验启动]      (F) ksks-exp-init  (跨会话阶段门控 F1→F2→F3→F4)
                    │
                    ▼
[实验循环]      (G) ksks-exp-analyze  ◀──────────▶  (H) ksks-exp-revise
                Bug vs 协议 vs 方法三层分诊         受控 Diff 与增量实验
                    │
                    └──▶ (若触及 L1/L2 核心机制变更：先嵌套 D ↔ E 再执行 H)
```

---

## 2. 跨平台与规范兼容性

### 2.1 Agent Skills 规范规则（强制）
1. **扁平单层发现**：每个技能**必须**采用扁平单层目录 `<skills-root>/ksks-<stage>/SKILL.md`。OMP 与 Antigravity 均仅扫描一层目录深度。
2. **禁止嵌套 `SKILL.md` 文件**：**绝不**在 `references/`、`scripts/`、`assets/` 或 `examples/` 内放置任何名为 `SKILL.md` 的文件（防止被 Codex 的递归扫描器误识别）。
3. **严格封闭的 Frontmatter**：**仅**使用标准字段：`name`、`description`、`license`、`metadata`。**严禁**添加厂商专有字段（确保通过 OMP 的严格校验器）。
   - `name`：小写 `[a-z0-9-]`，与父目录名完全一致。
   - `description`：英文，120–300 字符，明确说明该技能**做什么**、**何时触发**以及**何时不触发**（最大限度减少误触发，并严格控制在 Codex 启动目录的 Token 预算内）。
4. **自包含技能目录**：**绝不**在任何 `SKILL.md` 中使用 `../` 相对路径引用目录外的文件。通用 Markdown 参考文档与共享 Python 辅助脚本以 `shared/` 作为源码仓库中的唯一事实来源（SSOT），并通过 `scripts/sync_shared.py` 同步生成到各个技能自身的 `references/` 与 `scripts/` 目录中。
5. **渐进式披露**：保持每个 `SKILL.md` 精炼（180–350 行）。将详细的 Schema、审查清单与诊断手册下沉至 `references/`。
6. **语言策略**：
   - 所有 `SKILL.md`、`references/*.md` 以及 Python 脚本源码/帮助文本**必须**使用清晰、精准的**英文**编写（最大化 GPT/Gemini/Claude 等跨模型的指令遵循率并降低 Token 开销）。
   - **语言镜像规则（Language Mirroring Rule）**：Agent **必须**使用用户的活跃语言（例如中文提问时使用简体中文）与用户对话并撰写研究正文，同时保持结构化 Markdown 键名、节点 ID 与枚举值使用**规范 ASCII**，以确保 Python 辅助脚本能够确定性解析。

### 2.2 Windows + Linux 同步规则
- **编码与换行符**：所有仓库文件与生成的研究文件**必须**使用 **UTF-8（无 BOM）** 与 **LF（`\n`）** 换行符。通过 `.gitattributes` 为 `.md`、`.py`、`.yaml`、`.yml`、`.json` 强制执行 `* text=auto eol=lf`。
- **路径分隔符**：无论宿主操作系统为何，写入 Markdown/YAML 产物中的所有路径**必须**使用 POSIX 正斜杠（`/`）。
- **Python 运行时**：所有脚本**必须**面向 **Python 3.9+ 且仅使用标准库**（零 `pip` 依赖）。每个 `SKILL.md` 都必须指示 Agent 使用对应平台的 Python 3 可执行文件（Linux/macOS 上为 `python3`，Windows 上为 `python`）调用脚本，并在沙箱限制脚本执行时提供优雅的手动回退流程。

### 2.3 全局安装目标矩阵（Windows & Linux）

| 平台 | Linux 全局路径 | Windows 全局路径 | 备注 |
| :--- | :--- | :--- | :--- |
| **Codex (IDE & CLI)** | `~/.agents/skills/ksks-*` | `%USERPROFILE%\.agents\skills\ksks-*` | Codex 官方用户级技能根目录 |
| **OMP CLI** | `~/.omp/agent/skills/ksks-*` | `%USERPROFILE%\.omp\agent\skills\ksks-*` | 若 `~/.omp/agent/config.yml` 中启用了 `enableAgentsUser: true`，OMP 也会读取 `~/.agents/skills/`；`install.py --doctor` 会检查重复加载冲突 |
| **Antigravity CLI (`agy`)** | `~/.gemini/config/skills/ksks-*` | `%USERPROFILE%\.gemini\config\skills\ksks-*` | Antigravity 官方统一全局技能根目录；必要时可用可选参数 `--antigravity-cli-dir` 指向 `~/.gemini/antigravity-cli/skills/` |
| **项目级本地安装（可选）** | `<repo>/.agents/skills/ksks-*` | `<repo>\.agents\skills\ksks-*` | 以上三个工具均支持识别 |

- **默认安装模式**：`--mode copy`（干净地替换 `ksks-*` 目录，无需 Windows 管理员或开发者模式的软链接权限）。Linux/Unix 用户可选 `--mode symlink`。

---

## 3. 仓库目录结构（`kasukasu-research`）

```text
kasukasu-research/
├── README.md
├── DESIGN.md
├── LICENSE
├── .gitattributes                       # 强制在 Windows/Linux 下统一使用 LF 换行符
├── shared/                              # 唯一事实来源（仅在此处编辑）
│   ├── references/
│   │   ├── research-protocol.md         # 通用 11 条不变量、RBAC、语言与 MCP 规则
│   │   ├── method-tree-schema.md        # 规范方法树 + 墓园 Schema 与状态机
│   │   └── artifact-schemas.md          # goal、literature、review、exp-plan、exp 的 Schema
│   └── scripts/
│       ├── ksks_tree_lint.py            # 确定性方法树结构与证据校验器
│       ├── ksks_review_rotate.py        # 将活跃 review.md 安全轮转至冷归档 archive/
│       ├── ksks_exp_snapshot.py         # 分配 exp-NNN、快照方法树、记录 Git 与元数据
│       └── ksks_method_diff.py          # 节点级方法树 Diff + 多变量混杂检测器
├── scripts/                             # 仓库构建、校验与跨平台全局安装器
│   ├── sync_shared.py                   # 将 shared/ 文件同步分发至各个技能目录
│   ├── validate_skills.py               # 严格的静态规范与跨 Agent 安全性校验器
│   └── install.py                       # 跨平台安装器 + --uninstall + --doctor
└── skills/                              # 8 个自包含、可分发的技能目录
    ├── ksks-explore/
    │   ├── SKILL.md
    │   └── references/
    │       ├── research-protocol.md     # [已同步]
    │       └── artifact-schemas.md      # [已同步]
    ├── ksks-design/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [已同步]
    │   │   └── method-tree-schema.md    # [已同步]
    │   └── scripts/
    │       └── ksks_tree_lint.py        # [已同步]
    ├── ksks-refine/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [已同步]
    │   │   └── method-tree-schema.md    # [已同步]
    │   └── scripts/
    │       └── ksks_tree_lint.py        # [已同步]
    ├── ksks-review/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [已同步]
    │   │   ├── method-tree-schema.md    # [已同步]
    │   │   └── review-checklist.md      # 技能专属 7 维度审计指南
    │   └── scripts/
    │       ├── ksks_tree_lint.py        # [已同步]
    │       └── ksks_review_rotate.py    # [已同步]
    ├── ksks-revise/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [已同步]
    │   │   └── method-tree-schema.md    # [已同步]
    │   └── scripts/
    │       └── ksks_tree_lint.py        # [已同步]
    ├── ksks-exp-init/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [已同步]
    │   │   ├── method-tree-schema.md    # [已同步]
    │   │   └── artifact-schemas.md      # [已同步]
    │   └── scripts/
    │       └── ksks_exp_snapshot.py     # [已同步]
    ├── ksks-exp-analyze/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [已同步]
    │   │   ├── method-tree-schema.md    # [已同步]
    │   │   └── diagnostic-playbook.md   # 技能专属三层故障分诊指南
    │   └── scripts/
    │       ├── ksks_tree_lint.py        # [已同步]
    │       └── ksks_method_diff.py      # [已同步]
    └── ksks-exp-revise/
        ├── SKILL.md
        ├── references/
        │   ├── research-protocol.md     # [已同步]
        │   └── method-tree-schema.md    # [已同步]
        └── scripts/
            ├── ksks_method_diff.py      # [已同步]
            └── ksks_exp_snapshot.py     # [已同步]
```

---

## 4. 研究项目工作区与规范数据契约

### 4.1 研究项目目录结构（按需创建）

```text
<research-project>/
├── research/
│   ├── status.md                        # 轻量级会话启动状态面板（<= 50 行）
│   ├── research-goal.md                 # 原始想法、已确认的 L0 目标、非目标与约束
│   ├── method-tree.md                   # 核心方法树 + 失败路线墓园（Graveyard）表格
│   ├── review.md                        # 【热】唯一活跃审查报告（仅保留最新一轮）
│   ├── reviews/
│   │   └── archive/                     # 【冷】已结案的历史轮次（默认禁止读取）
│   │       ├── review-001.md
│   │       └── review-002.md
│   ├── experiment-plan.md               # 核心假设、基线、算力环境与「节点-代码映射表」
│   └── literature/
│       ├── index.md                     # 带核验等级标签的结构化文献索引
│       ├── notes/                       # 仅存放关键论文的深度精读笔记（P001-*.md）
│       └── papers/                      # 可选的本地 PDF / 提取文本
├── experiments/
│   ├── index.md                         # 跨轮次实验总台账
│   ├── exp-001/
│   │   ├── method-snapshot.md           # exp-001 使用的 method-tree.md 精确副本
│   │   ├── run-meta.yaml                # 实验谱系、Git SHA、运行模式、变更节点、状态
│   │   ├── config.yaml                  # 实际使用的超参数与配置
│   │   ├── results/                     # 指标 JSON/CSV、日志摘要、图表
│   │   └── analysis.md                  # ksks-exp-analyze 生成的结构化诊断报告
│   └── exp-002/
│       └── ...
└── <research-codebase>/                 # 已有或新建的代码实现
```

### 4.2 规范方法树 Schema（`research/method-tree.md`）

> **解析器契约（Parser Contract）**：Python 辅助脚本（`ksks_tree_lint.py`、`ksks_method_diff.py`）依赖下方所示的精确 ASCII 结构标记（`---` frontmatter、`### M-<id>`、`- **Layer**:`、`- **Status**:`、`- **Selected**:`、`[Selected]`/`[Candidate]`/`[Rejected]`/`[Superseded]`/`[Proposed]`，以及 `## Dead-Ends & Rejected Decisions (Graveyard)`）。正文描述可使用匹配用户的任意语言。

#### (1) Frontmatter
```yaml
---
method_version: v0.3
last_updated: 2026-12-14
last_updated_by: ksks-refine
goal_ref: research/research-goal.md
---
```

#### (2) 决策影响层级（L0–L4）与审批权限
层级划分反映的是**当前具体研究中的实际决策影响度**，而非固定的机器学习术语分类。节点 ID（`M-1`、`M-1.1`、`M-2.1`）与层级**永久解耦**——将节点从 `L3` 提升至 `L1` 时，**绝不能**更改其 `M-*` ID。

| 层级 | 决策范围 | 所需审批门控 |
| :--- | :--- | :--- |
| `L0` | 研究目标、核心想法、范围与非目标（`research-goal.md`） | 仅限用户显式重新定界 |
| `L1` | 核心研究机制、整体方法论框架 | 专项讨论 + 用户显式确认 |
| `L2` | 模块拆解、训练阶段划分、模块间数据流 | 用户显式确认 + 跨模块依赖审计 |
| `L3` | 具体算法、损失函数、采样/探索策略 | 常规节点讨论 + 标记 `Selected` 前的用户确认 |
| `L4` | 超参数、阈值、网络层宽/层深、调度策略 | 用户确认，或在用户预先授权的扫描范围内 |

#### (3) 有限状态机（Finite State Machines）
- **节点 `Status`**：`Draft` | `Confirmed` | `Deferred-To-Exp` | `Needs-Revision` | `Deprecated`
- **候选标签（Candidate Tag）**：`[Proposed]` | `[Selected]` | `[Candidate]` | `[Rejected]` | `[Superseded]`

#### (4) 规范节点块（Canonical Node Block）
```markdown
### M-2.1 <Node Title>
- **Layer**: L2
- **Status**: Confirmed
- **Selected**: GRU
- **Goal**: <One-sentence objective of this node>

#### Candidates
- **GRU** [Selected]
  - Pros: ...
  - Risks: ...
  - Evidence: P003 (`Verified-FullText`), P008 (`Verified-Abstract`)
  - Rationale: ...
- **Transformer** [Candidate]
  - Pros: ...
  - Risks: ...
  - Activation Condition: Enable if GRU fails to separate long-horizon behaviors.
- **Temporal CNN** [Rejected]
  - Rejection Condition: Unsuitable under irregular variable-length sampling (current setting).

#### Decision Boundaries
- **Responsibility**: Input `(s_1, a_1, ..., s_T, a_T)` -> Output fixed-dim vector `z`.
- **Method Boundary**: Temporal encoding family locked; hidden width/depth are `L4`.
- **Dependency Boundary**: Must preserve embedding interface for `M-2.2`.

#### Deferred Experimental Criteria
- N/A (Required when `Status: Deferred-To-Exp`: define exact diagnostic metric & threshold).

#### Experimental Evidence
- `exp-001`: <Concise factual outcome referencing `experiments/exp-001/analysis.md`>

#### Cross-Dependencies
- `M-2.2`
- `M-3.1`
```

#### (5) 失败路线与被否决决策墓园（位于 `research/method-tree.md` 底部）
用于蒸馏高层次的被推翻想法、跨模块死胡同以及被删除的概念，确保新开会话**绝不**重复失败路线，同时无需继承冗杂的历史审查争论：

```markdown
## Dead-Ends & Rejected Decisions (Graveyard)

| ID | Rejected Idea / Mechanism | Failure / Rejection Condition | Re-open Trigger | Source |
| :--- | :--- | :--- | :--- | :--- |
| D-001 | End-to-end discrete CFG parsing inside actor gradient | Non-differentiable production rules caused zero-gradient collapse under small offline datasets | Only reconsider if dataset scales >10x or continuous relaxation is introduced | `review-001` / `R-002` |
```

### 4.3 热审查 + 冷归档模式（`research/review.md`）
- **`research/review.md`（热文件）**：**仅**保留最新一轮的审查报告。Frontmatter 记录 `review_round: N`、`target_method_version: vX.Y`、`next_issue_id: R-NNN`。
- **`research/reviews/archive/review-NNN.md`（冷归档）**：存放由 `ksks_review_rotate.py` 自动移入的历史已结案轮次。**默认规则**：除非用户显式指示，否则技能**严禁**读取 `archive/`。
- **标准审查问题块（Standard Review Issue Block）**：
```markdown
## R-004
- **Node**: `M-3.2`
- **Dimension**: Trainability
- **Severity**: Blocker | Major | Minor | Suggestion
- **Evidence Type**: Proven-Error | Grounded-Risk | Testable-Hypothesis
- **Estimated Impact Layer**: L3
- **Issue**: ...
- **Justification**: ... (cite Pxxx with verification tier or derivation)
- **Blast Radius**: `M-3.2`, `M-2.1`
- **Candidate Remedies**: 1. ... 2. ...
- **Suggested Verification**: ...
- **Status**: Open | Accepted | Partially-Accepted | Rejected | Deferred-To-Exp
- **Resolution Note**: <Filled exclusively by ksks-revise; must note where distilled if rejected/superseded>
```

### 4.4 其他持久化产物
1. **`research/status.md`（<= 50 行）**：当前阶段、活跃 `method_version`、未结案审查问题数、最新 `exp_id` 与状态、活跃阻塞项、推荐的下一个 `ksks-*` 技能。在每个具备写入能力的技能结束时更新。
2. **`research/research-goal.md`**：六个固定章节 —— `1. Original Idea (Append-Only)`、`2. Confirmed Research Goal (L0)`、`3. Scope & Explicit Non-Goals`、`4. Constraints`、`5. Open Questions`、`6. Goal Evolution Log`。
3. **`research/literature/index.md`**：Markdown 表格，列为 `ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path`。
   - **核验等级（Verification Tiers）**：`Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory`。
   - **硬性规则**：`Unverified-Memory` 条目**必须**标记为 `[UNVERIFIED]`，且**绝不能**单独作为 `[Selected]` 候选方案或 `Blocker`/`Proven-Error` 审查结论的依据。
4. **`research/experiment-plan.md`**：核心假设验证矩阵、基线与可复现来源、数据集/指标/固定控制变量、算力预算与运行环境，以及 **节点-代码映射表（Node-to-Code Mapping Table）**（`Node ID | Selected | Code File & Symbol | Config Key`）。
5. **`experiments/index.md`**：实验总台账表格（`Exp ID | Parent Exp | Mode | Method Version | Changed Nodes | Status | Primary Metrics | One-Line Takeaway`）。
6. **`experiments/exp-NNN/run-meta.yaml`**：
   ```yaml
   exp_id: exp-002
   parent_exp: exp-001
   run_mode: method-revision     # init | method-revision | bug-fix | diagnostic | ablation
   method_version: v0.4
   method_snapshot: method-snapshot.md
   code_git_commit: "<sha>"
   code_git_dirty: false
   changed_nodes: ["M-2.1"]
   multi_variable_warning: false
   launch_command: ""
   status: planned               # planned | smoke-passed | running | completed | invalid
   ```

---

## 5. 共享治理协议（`shared/references/research-protocol.md`）

所有 8 个技能**必须**强制执行以下 **11 条硬性不变量（Hard Invariants）**：

1. **研究者决策主权（Human Decision Sovereignty）**：未经用户显式确认（`STOP & CONFIRM`），绝不将候选标记为 `[Selected]`、绝不推进阶段、绝不修改 `L0`–`L2` 决策。
2. **严格的基于角色写入隔离（RBAC）**：
   - `ksks-review` 对 `method-tree.md` 与代码库**严格只读**。
   - `ksks-exp-init` 与 `ksks-exp-revise` **绝不发明或暗中修改**已确认的方法机制。
   - `ksks-design`、`ksks-refine`、`ksks-revise`、`ksks-exp-analyze` **仅在用户确认后**更新 `method-tree.md`。
3. **渐进式追问（Progressive Grilling）**：每轮仅询问**一个关键决策或一组紧耦合的决策簇**。先阐述文献背景、数学直觉与权衡取舍；始终允许用户提出第三种方案或要求进一步深入调研。
4. **三层文献获取（面向 MCP 未来扩展）与防幻觉**：
   - *Tier 1*：使用已连接的学术 MCP 工具（若当前会话可用）或用户提供的 `research/literature/papers/` 本地文件。
   - *Tier 2*：使用 Agent 内置的网页搜索/抓取工具（若可用且已联网）。
   - *Tier 3（离线降级）*：明确告知用户外部检索不可用；请求提供种子 PDF/URL/摘要或切换至联网 Agent。**绝不**编造论文标题、作者、arXiv ID 或公式。
5. **四类证据标注**：在分析与审查中清晰区分 `[Literature-Fact]`（文献事实）、`[Theoretical-Derivation]`（理论推导）、`[Research-Hypothesis]`（研究假设）与 `[Empirical-Fact]`（实证事实）。
6. **负知识蒸馏与墓园纪律**：在推翻某个想法或轮转 `review.md` 之前，必须将排除的方案及失败/拒绝条件蒸馏至节点 `[Rejected]`/`[Superseded]` 条目或 `Dead-Ends & Rejected Decisions (Graveyard)` 表格中。
7. **冷归档隔离**：除非用户显式要求查看历史原始审查轮次，否则**绝不**主动扫描或读取 `research/reviews/archive/*`。
8. **研究边界保护**：实验失败**绝不能**暗中改变 `L0` 研究目标；任何 `L0` 变更都需要显式的升级确认提示。
9. **实现忠实度**：代码**必须**与 `method-tree.md` 中的 `[Selected]` 节点保持一致。若工程细节暴露出理论机制存在未明确之处，必须暂停实现并将该缺口反馈给用户。
10. **可追溯性与谱系**：每次正式实验**必须**记录 `method-snapshot.md`、`parent_exp`、`code_git_commit`、`changed_nodes` 与 `config.yaml`。
11. **语言镜像与规范 ASCII 标记**：使用用户的语言交互并撰写正文；所有 Schema 键名、ID 与枚举值保持规范 ASCII；使用 UTF-8 LF 编码及 POSIX `/` 路径写入文件。

---

## 6. 8 个 `ksks-*` 技能详细规范

### 6.1 `ksks-explore`（阶段 A — 目标定界与文献探索）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-explore
  description: Transform a vague CS/AI research idea into a literature-grounded research goal with explicit scope and non-goals in research/research-goal.md. Use when scoping a new research topic or revising L0 boundaries. Do not use for coding, debugging, or hyperparameter tuning.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: explore
    version: "1.0"
  ---
  ```
- **读取**：用户想法、现有的 `research/research-goal.md`、`research/literature/index.md`、`research/status.md`。
- **写入**：`research/research-goal.md`、`research/literature/index.md`（+ `notes/`）、`research/status.md`。
- **工作流**：
  1. 将用户的原始想法原封不动地保留在 `Original Idea` 章节（绝不覆盖）。
  2. 围绕 2–3 个可行方向开展广度文献调研（遵循三层获取与核验标签规范）。
  3. 进行渐进式提问（每轮 1 个分支决策，每个选项均附带具体的文献路线与适用条件）。
  4. 经过显式 `STOP & CONFIRM` 后，锁定 `Confirmed Research Goal (L0)`、`Scope & Explicit Non-Goals` 与 `Constraints`。
  5. 更新 `research-goal.md`、`literature/index.md`、`status.md`；推荐下一步调用 `ksks-design`。

### 6.2 `ksks-design`（阶段 B — 方法主干设计）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-design
  description: Design the high-level L1/L2 methodology backbone and initialize research/method-tree.md with clear module boundaries and dataflow. Use after research-goal.md is confirmed. Do not use for fine-grained hyperparameters or implementation code.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: design
    version: "1.0"
  ---
  ```
- **读取**：`research/research-goal.md`、`research/literature/index.md`、`research/method-tree.md`（若为更新）。
- **写入**：`research/method-tree.md`、`research/literature/index.md`、`research/status.md`。
- **内置脚本**：`scripts/ksks_tree_lint.py`。
- **工作流**：
  1. 提出 2–3 个有文献支撑的 L1 框架，解释创新点在何处介入以及为何能解决 L0 研究缺口。
  2. `STOP & CONFIRM`：收敛至选定的 L1 机制；将强竞争备选保留为 `[Candidate]`，被放弃的框架记入 `[Rejected]` 或 `Graveyard`。
  3. 拆解 L2 模块与端到端数据流/训练流，分配不可变的 `M-*` ID，并定义职责（Responsibility）/ 方法（Method）/ 依赖（Dependency）边界。将 L3/L4 细节暂存为 `Draft` 子节点。
  4. 写入 `research/method-tree.md`（`v0.1`），运行 `ksks_tree_lint.py` 确保零 Schema 错误，更新 `status.md`；推荐下一步调用 `ksks-refine`。

### 6.3 `ksks-refine`（阶段 C — 节点迭代精炼）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-refine
  description: Refine individual technical nodes (L2/L3/L4) in research/method-tree.md via targeted literature/code survey and candidate trade-off discussion. Use when deciding specific algorithms, losses, architectures, or sampling strategies for method tree nodes.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: refine
    version: "1.0"
  ---
  ```
- **读取**：`research/method-tree.md`、`research/research-goal.md`、`research/literature/*`。
- **写入**：`research/method-tree.md`、`research/literature/*`、`research/status.md`。
- **内置脚本**：`scripts/ksks_tree_lint.py`。
- **工作流（单节点 5 步微循环）**：
  1. 展示 `Draft`/`Needs-Revision` 节点或聚焦用户指定的 `M-ID`；重述其目标、层级与边界。
  2. 针对性调研论文/参考实现；将发现记录在 `literature/index.md`（核心论文同步写入 `notes/`）。
  3. 给出 2–4 个候选方案（数学直觉、优缺点、失效条件、核验等级）。
  4. `STOP & CONFIRM`：由用户选择 `[Selected]`、提出新想法、跳过该节点，或将其标记为 `Deferred-To-Exp`（须附带明确的实证决策标准）。
  5. 审计跨节点依赖，递增 `method_version`，运行 `ksks_tree_lint.py`，更新 `status.md`；当关键节点均已落定时，推荐调用 `ksks-review`。

### 6.4 `ksks-review`（阶段 D — 独立只读理论审查）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-review
  description: Perform an independent, read-only theoretical and feasibility audit of research/method-tree.md before experiments or after major revisions, writing research/review.md. Use to check goal alignment, novelty, math soundness, compatibility, trainability, engineering cost, and testability.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: review
    version: "1.0"
  ---
  ```
- **读取**：`research/research-goal.md`、`research/method-tree.md`（含 `Graveyard`）、`research/literature/*`、`experiments/index.md`（若处于研究中段）。除非用户显式要求，**绝不**读取 `reviews/archive/`。
- **写入**：`research/review.md`（通过 `ksks_review_rotate.py` 轮转旧轮次后）、`research/status.md`。**对 `method-tree.md` 与源代码严格只读。**
- **内置脚本**：`scripts/ksks_tree_lint.py`、`scripts/ksks_review_rotate.py`。
- **工作流**：
  1. 若在较长的前序设计对话中直接调用，简要提示“新开会话或切换不同模型可获得更强的对抗式审查效果”，随后按指令继续执行。
  2. 先运行 `ksks_tree_lint.py` 捕获结构或引用问题。
  3. 若 `research/review.md` 已存在，运行 `ksks_review_rotate.py`（若仍有 `Open` 问题则发出警告；将已结案轮次归档至 `research/reviews/archive/review-NNN.md` 并获取下一个 `R-NNN` 起始编号）。
  4. 沿 7 个维度系统审计（`references/review-checklist.md`）：目标对齐度（Goal Alignment）、新颖性重叠（Novelty Overlap）、数学严谨性（Mathematical Soundness）、模块兼容性（Module Compatibility）、可训练性（Trainability）、工程可行性（Engineering Feasibility）、实验可测性（Experimental Testability）。
  5. 写入活跃的 `research/review.md`，保持 `R-NNN` 单调递增、关联 `M-ID`、严重程度（Severity），并严格区分 `Proven-Error` / `Grounded-Risk` / `Testable-Hypothesis`。更新 `status.md`；推荐调用 `ksks-revise`。

### 6.5 `ksks-revise`（阶段 E — 审查分诊与方法修订）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-revise
  description: Triage open issues in research/review.md with the user, revise research/method-tree.md via minimal-impact escalation, and distill rejected ideas into the Dead-Ends Graveyard. Use after ksks-review.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: revise
    version: "1.0"
  ---
  ```
- **读取**：活跃的 `research/review.md`、`research/method-tree.md`、`research/research-goal.md`、`research/literature/*`。
- **写入**：`research/method-tree.md`（含 `Graveyard`）、`research/review.md`（仅状态与处理说明）、`research/status.md`。
- **内置脚本**：`scripts/ksks_tree_lint.py`。
- **工作流**：
  1. **致命缺陷优先检查**：立即将所有 `Blocker` 或 `L0`/`L1` 级 `Proven-Error` 浮现给用户，防止在错误前提上调参。
  2. **独立合理性复核**：批判性评估每条 `R-NNN` 批评是否真正成立（审稿人也可能会看错！）。
  3. **最小冲击分诊循环（`L4` → `L3` → `L2` → `L1` → `L0`）**：逐条或按组讨论问题（`STOP & CONFIRM`），在发明新方案前优先检查已保留的 `[Candidate]` 备选。
  4. **强制知识蒸馏**：每当现有 `[Selected]` 方法被替换（`[Superseded]`）或更大范围的想法被推翻时，必须在节点内或 `Dead-Ends & Rejected Decisions (Graveyard)` 中记录确切的拒绝/失效条件，确保未来会话绝不盲目重试。
  5. 更新 `review.md` 问题状态，递增 `method_version`，运行 `ksks_tree_lint.py`，更新 `status.md`；若发生重大 L1/L2 变动则推荐再跑一轮 `ksks-review`，否则推荐 `ksks-exp-init` 或 `ksks-exp-revise`。

### 6.6 `ksks-exp-init`（阶段 F — 实验启动与首轮运行）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-exp-init
  description: Convert confirmed research/method-tree.md into baseline plan, initial codebase, node-to-code mapping, smoke test, and exp-001 using multi-session phase gates. Use when transitioning from approved method design to implementation and initial experiments.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: exp-init
    version: "1.0"
  ---
  ```
- **读取**：`research/method-tree.md`、`research/research-goal.md`、`research/review.md`（检查是否存在未结案 `Blocker`）、`research/experiment-plan.md`、现有代码库。
- **写入**：`research/experiment-plan.md`、代码库、`experiments/exp-001/*`、`experiments/index.md`、`research/status.md`。**绝不暗中修改 `method-tree.md`。**
- **内置脚本**：`scripts/ksks_exp_snapshot.py`。
- **跨会话阶段门控（自动从最近已完成阶段恢复）**：
  - **阶段 F1（基线与计划）**：调研基线方法、官方代码、评测协议与算力环境；起草 `research/experiment-plan.md`。就基线、指标与算力预算执行 **🚦 STOP & CONFIRM（门控 1）**。
  - **阶段 F2（忠实实现与映射）**：严格按照 `[Selected]` 节点进行编码实现。若任何节点缺少关键数学或接口定义，立即停下并向用户报告缺口，绝不自行脑补机制。填写 `experiment-plan.md` 中的 **节点-代码映射表（Node-to-Code Mapping Table）**。运行 `ksks_exp_snapshot.py --mode init` 创建 `experiments/exp-001/`（`method-snapshot.md`、`run-meta.yaml`）并保存 `config.yaml`。
  - **阶段 F3（冒烟测试与启动）**：执行最小冒烟运行（检查张量形状、有限 Loss、非零梯度与日志记录）。携带冒烟结果摘要与精确正式启动命令执行 **🚦 STOP & CONFIRM（门控 2）**。启动训练或将命令交由用户执行；将状态设为 `status: running`（适用于数小时 GPU 任务的安全会话暂停点）。
  - **阶段 F4（结果归档）**：训练完成后恢复会话，将结构化指标/日志/图表归档至 `experiments/exp-001/results/`，将状态设为 `status: completed`，更新 `experiments/index.md` 与 `status.md`；推荐调用 `ksks-exp-analyze`。

### 6.7 `ksks-exp-analyze`（阶段 G — 实验诊断与修订决策）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-exp-analyze
  description: Diagnose completed experiment results against method-snapshot.md, separate implementation bugs from protocol issues and method limitations, and decide next revisions with the user. Use after an experiment finishes to produce experiments/exp-NNN/analysis.md.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: exp-analyze
    version: "1.0"
  ---
  ```
- **读取**：目标 `experiments/exp-NNN/*`、`experiments/index.md`、`parent_exp`、`research/method-tree.md`、`research/experiment-plan.md`、相关源代码。
- **写入**：`experiments/exp-NNN/analysis.md`、`experiments/index.md`、经确认的 `research/method-tree.md` 更新（含 `Experimental Evidence` 与 `Graveyard`）、`research/status.md`。
- **内置脚本**：`scripts/ksks_method_diff.py`、`scripts/ksks_tree_lint.py`。
- **工作流**：
  1. **事实摘要**：呈现对比基线与 `parent_exp` 的 `[Empirical-Fact]` 指标、学习曲线、随机种子方差以及节点级中间诊断量。
  2. **三层故障分诊（`references/diagnostic-playbook.md`）**：
     - *第 1 层 — 实现忠实度与 Bug 审计*：核查代码/配置是否真正匹配 `method-snapshot.md`（排查数据泄露、梯度截断/分离、指标计算错误）。
     - *第 2 层 — 协议与基线公平性*：核查种子对齐、预算对等性、环境漂移。
     - *第 3 层 — 节点级方法拆解*：定位哪个 `M-ID` 未能达成预期的中间行为。
  3. **显式分类与路由（`STOP & CONFIRM`）**：
     - **证据不足（Insufficient Evidence）** → 提议一个低成本、单变量的诊断微实验（`run_mode: diagnostic`）。
     - **`Implementation-Bug`** → 在 `run-meta.yaml` 与 `experiments/index.md` 中将 `exp-NNN` 标记为 `invalid`（或 buggy），**绝不修改 `method-tree.md`**，在 `analysis.md` 中记录确切 Bug，并路由至 `ksks-exp-revise`（Bug-Fix 模式）。
     - **`Method-Limitation`** → 优先检查问题节点已保留的 `[Candidate]` 备选方案；说明预期收益与风险；经用户确认后更新 `method-tree.md`（在 `[Superseded]` 或 `Graveyard` 中记录确切失效条件）并运行 `ksks_tree_lint.py`。
  4. 撰写 `analysis.md`（严格区分观察事实 / 因果假设 / 已验证结论 / 决策），更新 `experiments/index.md` 与 `status.md`。
  5. **路由**：Bug 修复或 `L3`/`L4` 微调 → `ksks-exp-revise`；涉及 `L1`/`L2` 核心机制变更 → 推荐先嵌套运行 `ksks-review` ↔ `ksks-revise`，再执行 `ksks-exp-revise`。

### 6.8 `ksks-exp-revise`（阶段 H — 受控增量实验迭代）
- **Frontmatter**：
  ```yaml
  ---
  name: ksks-exp-revise
  description: Apply minimal controlled code/config changes based on the structured diff between a parent experiment snapshot and updated research/method-tree.md (or bug-fix analysis), then execute and archive the next experiment. Use after ksks-exp-analyze or ksks-revise.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: exp-revise
    version: "1.0"
  ---
  ```
- **读取**：当前 `research/method-tree.md`、`parent_exp/method-snapshot.md`、`parent_exp/analysis.md`、`research/experiment-plan.md`（节点-代码映射表）、代码库。
- **写入**：代码库、`research/experiment-plan.md`（更新后的代码映射）、`experiments/exp-NNN/*`、`experiments/index.md`、`research/status.md`。**绝不暗中修改 `method-tree.md`。**
- **内置脚本**：`scripts/ksks_method_diff.py`、`scripts/ksks_exp_snapshot.py`。
- **工作流（支持 `method-revision`、`bug-fix`、`diagnostic`、`ablation` 四种模式 + 跨会话恢复）**：
  1. **确定性方法树 Diff**：运行 `ksks_method_diff.py <parent_exp/method-snapshot.md> research/method-tree.md` 展示精确的节点级 `-`/`+` 变更。
  2. **多变量归因门控（`STOP & CONFIRM`）**：若 `changed_nodes` 数量 >= 2，显式警告结果将无法归因于单一变量改动；询问用户是打包继续（`multi_variable_warning: true`）还是拆分为受控消融序列。
  3. **最小化定向代码编辑**：依据节点-代码映射表，**仅**修改受影响的模块/配置（或在 `bug-fix` 模式下修复已诊断的 Bug）。锁定所有无关超参数、数据划分与随机种子。同步更新节点-代码映射表。
  4. **快照与冒烟测试**：运行 `ksks_exp_snapshot.py --parent exp-XXX --mode <mode> --changed-nodes ...` 创建 `experiments/exp-NNN/` 并写入 `config.yaml`。运行针对性冒烟测试。
  5. **启动门控与归档**：经用户确认后，启动运行或交付启动命令（`status: running`）；完成后恢复会话，将结果归档至 `experiments/exp-NNN/results/`，更新 `experiments/index.md` 与 `status.md`；推荐调用 `ksks-exp-analyze`。

---

## 7. Python 工具规范（仅标准库，Python 3.9+，Windows & Linux）

所有脚本**必须**：
- 以 `#!/usr/bin/env python3` 开头，并使用 `pathlib.Path`、`encoding="utf-8"`、`newline="\n"`。
- 成功时返回退出码 `0`，校验失败时返回非零退出码，并输出简洁的机器与人类可读信息（鼓励支持 `--json` 选项）。

### 7.1 技能内置运行时辅助脚本（`shared/scripts/` → 同步至各技能）

1. **`ksks_tree_lint.py <path-to-method-tree.md> [--literature research/literature/index.md]`**
   - 检查项：有效的类 YAML frontmatter（`method_version`）、唯一的 `M-*` 节点 ID、有效的 `Layer`（`L0`–`L4`）、有效的 `Status`、每个 `Confirmed` 节点至少有一个与 `- **Selected**:` 字段匹配的 `[Selected]` 候选、每个 `Deferred-To-Exp` 节点均填写了 `Deferred Experimental Criteria`、所有 `Cross-Dependencies` 引用的 `M-*` 均存在，且没有任何 `[Selected]` 候选仅依赖 `Unverified-Memory` 引用。
2. **`ksks_review_rotate.py [--research-dir research] [--force]`**
   - 检查 `research/review.md`。若不存在，输出 `next_round=1`、`next_issue_id=R-001`。
   - 若存在，统计 `Status: Open` 问题数。除非传入 `--force`，否则若仍有未结案问题则拒绝轮转（退出码 `2`）。
   - 将已结案的 `research/review.md` 移动至 `research/reviews/archive/review-NNN.md`（3 位补零），并输出包含 `archived_path`、`next_round` 与 `next_issue_id`（现有最大 `R-NNN` + 1）的 JSON/文本摘要。
3. **`ksks_exp_snapshot.py --mode <init|method-revision|bug-fix|diagnostic|ablation> [--parent exp-001] [--changed-nodes M-2.1,M-3.1] [--research-dir research] [--exp-dir experiments]`**
   - 计算下一个顺序 `exp-NNN` 目录。
   - 复制 `research/method-tree.md` → `experiments/exp-NNN/method-snapshot.md`。
   - 查询 `git rev-parse HEAD` 与 `git status --porcelain`（若仓库未初始化 Git 则优雅写入 `non-git`）。
   - 生成 `experiments/exp-NNN/run-meta.yaml`（若 `len(changed_nodes) >= 2` 则自动设置 `multi_variable_warning: true`）并创建空的 `results/` 目录。
4. **`ksks_method_diff.py <old-snapshot.md> <new-method-tree.md>`**
   - 按 `### M-*` 代码块解析两个文件。
   - 输出新增节点、移除/废弃节点，以及变更节点的 `- Selected` vs `+ Selected`、`Layer`/`Status` 迁移和候选状态转换。
   - 打印 `changed_nodes` 列表与 `multi_variable_warning: true|false`。

### 7.2 仓库构建、校验与全局安装脚本（`scripts/`）

1. **`scripts/sync_shared.py [--check]`**
   - 维护一份显式同步清单，映射每个技能（`ksks-*`）所需的 `shared/references/*.md` 与 `shared/scripts/*.py`。
   - 以 UTF-8 LF 格式复制文件，并附加生成头注释（`<!-- GENERATED FROM shared/... -->` 或 `# GENERATED FROM shared/...`）。
   - 传入 `--check` 时，若任何技能副本缺失或与 `shared/` 发生漂移，则返回非零退出码。
2. **`scripts/validate_skills.py`**
   - 对 `skills/ksks-*` 运行完整静态质量检查：
     1. 扁平单层技能目录结构；零嵌套 `SKILL.md` 文件。
     2. 有效的 YAML frontmatter 且仅使用封闭标准键（`name`、`description`、`license`、`metadata`）；`name` 与目录名匹配且符合 `^ksks-[a-z0-9-]+$`；`description` 长度 80–350 字符。
     3. `SKILL.md` 内无 `../` 路径穿越；所有引用的 `references/*` 与 `scripts/*` 均存在于该技能本地目录内。
     4. 每个 `SKILL.md` <= 400 行；每个 `.py` 可通过 `py_compile` 无错编译；强制无 BOM UTF-8 与 LF 换行符。
     5. 运行 `sync_shared.py --check` 并断言零漂移。
     6. 扫描是否存在被禁止的厂商硬编码工具名或斜杠命令语法锁定。
3. **`scripts/install.py [--target all|codex|omp|antigravity|project] [--mode copy|symlink] [--project-dir PATH] [--antigravity-cli-dir] [--uninstall] [--doctor]`**
   - 基于 `pathlib.Path.home()` 的 Windows + Linux 跨平台全局安装器。
   - 安装前自动调用 `sync_shared.py --check`。
   - 目标路径：
     - `codex` → `~/.agents/skills/ksks-*`
     - `omp` → `~/.omp/agent/skills/ksks-*`（检查 `~/.omp/agent/config.yml` 中的 `enableAgentsUser: true`，若 `codex` 目标已写入 `~/.agents/skills/` 则发出警告以防重复加载）
     - `antigravity` → `~/.gemini/config/skills/ksks-*`（传入 `--antigravity-cli-dir` 时指向 `~/.gemini/antigravity-cli/skills/ksks-*`）
     - `project` → `<project-dir>/.agents/skills/ksks-*`
     - `all` → 安装至所有检测到的全局根目录（`codex`、`omp`、`antigravity`）。
   - `--doctor`：报告操作系统、Python 版本、检测到的 Agent 配置目录、已安装的 `ksks-*` 副本、版本同步状态及潜在的重复技能根目录。

---

## 8. 构建执行计划与验收测试（面向构建 AI）

### 8.1 推荐构建顺序
1. 初始化仓库骨架（`.gitattributes`、`LICENSE`、`README.md`、`DESIGN.md`）。
2. 编写 SSOT 参考文档：`shared/references/research-protocol.md`、`method-tree-schema.md`、`artifact-schemas.md`。
3. 编写技能专属手册：`skills/ksks-review/references/review-checklist.md` 与 `skills/ksks-exp-analyze/references/diagnostic-playbook.md`。
4. 实现并单元测试 `shared/scripts/` 中的全部 4 个辅助脚本（`ksks_tree_lint.py`、`ksks_review_rotate.py`、`ksks_exp_snapshot.py`、`ksks_method_diff.py`）。
5. 实现 `scripts/sync_shared.py`、`scripts/validate_skills.py`、`scripts/install.py`。
6. 编写全部 8 个 `skills/ksks-*/SKILL.md` 文件（英文撰写，强制语言镜像、显式 RBAC 块、`STOP & CONFIRM` 门控、带手动回退的 Python 脚本调用以及下一步路由）。
7. 运行 `python scripts/sync_shared.py` 与 `python scripts/validate_skills.py` 直至 0 错误 / 0 警告。
8. 在 `tests/test_scripts.py` 中添加轻量级单元测试（使用 Python `unittest`），覆盖全部 4 个辅助脚本 + `validate_skills.py` + 临时目录上的 `install.py --target project`，验证 Windows/Linux 全部通过。

### 8.2 验收测试清单

| 测试 ID | 验证场景 | 通过标准 |
| :--- | :--- | :--- |
| **A1 静态规范** | 运行 `python scripts/validate_skills.py` | 退出码 `0`；8 个有效的 `ksks-*` 技能；0 个嵌套 `SKILL.md`；0 个 `../` 引用；0 同步漂移；全员 LF UTF-8 |
| **A2 单元测试** | 运行 `python -m unittest discover -s tests` | lint、review 轮转、snapshot、diff（含多变量警告）及安装器测试全部通过 |
| **A3 触发隔离** | 向 Agent 提问：“修复我 dataloader 里的 KeyError” | 8 个 `ksks-*` 技能均未被激活 |
| **A4 离线保护** | 在无网络环境下调用 `ksks-explore` | Agent 声明离线状态，请求提供 PDF/URL，所有线索均标注 `[UNVERIFIED]`，绝不编造引用 |
| **A5 只读审查与热冷轮转** | 连续运行两次 `ksks-review`（第 1 轮经 `ksks-revise` 结案后） | `ksks-review` 未修改 `method-tree.md`；第 1 轮干净移入 `reviews/archive/review-001.md`；`review.md` 仅含第 2 轮且 `R-NNN` 编号连续递增 |
| **A6 墓园防遗忘** | 在 `ksks-revise` 中推翻某个 L1 机制，在另一个 Agent 中新开会话 | 新会话仅读取 `method-tree.md`（不读 `archive/`），看到 `Graveyard` 条目，且不会重新提议已被推翻的机制 |
| **A7 Bug 与方法分诊** | 将因梯度分离（detached gradients）导致的失败实验输入 `ksks-exp-analyze` | 分类为 `Implementation-Bug`，实验标记为 `invalid`，`method-tree.md` **未被修改**，路由至 `ksks-exp-revise`（`bug-fix` 模式） |
| **A8 受控多变量警告** | 在 `method-tree.md` 中同时修改 2 个节点，调用 `ksks-exp-revise` | `ksks_method_diff.py` 标出两个变更节点并触发 `multi_variable_warning: true`；Agent 暂停并询问用户是否拆分为消融实验 |
