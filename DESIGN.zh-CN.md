# KasuKasu Research (`kasukasu-research`) — 完整技术规范

**[English](DESIGN.md) | [简体中文](DESIGN.zh-CN.md)**

- **版本**：v1.3
- **技能前缀**：`ksks-*`（共 12 个独立技能：`ksks-ask` + 3 个学习与知识库技能 + 8 个阶段技能）
- **目标平台**：OpenAI Codex（IDE 插件与 CLI）、OMP / Oh My Pi（CLI）、Google Antigravity CLI（`agy`），以及任何兼容 `agentskills.io` / `npx skills` 的 Agent（Claude Code、Cursor 等）
- **目标操作系统**：Windows 与 Linux（跨平台同步科研工作流）
- **安装方式**：`npx skills@latest add <owner>/kasukasu-research -g --skill '*' --copy -y`（一键 CLI 安装）与 `python scripts/install.py`（零 Node 依赖的 Python 3.9+ 纯标准库安装器）
- **规范遵循**：Agent Skills 开放规范（`agentskills.io`）——自包含技能目录（`SKILL.md`、`references/`、`scripts/`），仅依赖 Python 3.9+ 标准库。

---

## 1. 架构概览与核心范式

### 1.1 人机协同科研范式
- **研究者（人类）** 掌握研究方向、创新点立意、跨模型分歧裁决、技术权衡、阶段推进与停止标准。
- **Agent** 负责经过核验的文献调研、多模型压力测试、候选方案发掘、理论审计、忠实工程实现与结构化实验诊断。
- **持久化状态** 独占式地保存在用户科研仓库内的纯文本 UTF-8 LF Markdown + YAML 文件（`research/` 与 `experiments/`）中，支持跨会话、跨模型、跨操作系统（Windows/Linux）以及跨 Agent（Codex/OMP/Antigravity）的零复制粘贴无缝切换。

### 1.2 明确的非目标
- 不涉及论文撰写、LaTeX 排版或投稿润色。
- 不支持无人值守的自主科研循环、全自动创新点生成或无监督超参数扫描。
- 不设置总控编排守护进程、数据库或厂商锁定。

### 1.3 系统拓扑与多模型循环

```text
[导航顾问] (?) ksks-ask ── 只读查看当前进度、知识库状态与下一步技能建议（随时可调用）

┌── 主线科研轨（Main-Line Research） ────────────────────────────────────────────────────────────────┐
│                                                                                                    │
│  [准备阶段]  (A) ksks-explore ──▶ (B) ksks-design ──▶ (C) ksks-refine                              │
│               目标定界与多模型辩论   整体方法主干拆解     具体模块与算法选型                       │
│                                                                 │                                  │
│                             ┌───────────────────────────────────┘                                  │
│                             ▼                                                                      │
│  [理论循环]  (D) ksks-review ◀──────────────────────▶ (E) ksks-revise                              │
│               只读独立理论审计                          针对性修订 + 记录已排除路线                │
│                   │                                                                                │
│                   ▼ (研究者确认进入实验阶段)                                                       │
│  [实验循环]  (F) ksks-exp-init ──▶ (G) ksks-exp-analyze ◀──────▶ (H) ksks-exp-revise               │
│               基线规划与 exp-001    Bug/评测/方法三层分诊         受控单变量增量实验               │
│                                         └──▶ (若整体方法框架大改：先回 D ↔ E 再执行 H)             │
│                                                                                                    │
└───────────┬───────────────────────────────────────────────────────────▲────────────────────────────┘
            │ 1. 对话途中遇到陌生概念 / 公式 / 论文                     │ 4. 主线技能启动自动读取：
            │    调用 (L1) ksks-mark（查重 + 两句平实话简答）           │    • 读取 insights.md 待处理启发
            ▼                                                           │    • 按需从 knowledge/index.md
   [待学问题清单] research/learning/items/L-NNN.md                      │      调取已沉淀的概念与论文笔记
            │                                                           │
            │ 2. 新开会话调用 (L2) ksks-learn（小霞霞陪学）             │
            ▼                                                           │
┌── 3. 个人学术知识库 & 反向启发引擎（边学边写推演流笔记） ─────────────┴────────────────────────────┐
│  • 边学边记因果推演流笔记（(L2) ksks-learn）：                                                     │
│      - 跨论文概念/机制笔记：research/knowledge/concepts/K-NNN-*.md                                 │
│      - 单篇论文精读笔记：  research/literature/notes/Pxxx-*.md（跨问题持续向同一篇增补）           │
│      - 统一知识库总目录：  research/knowledge/index.md                                             │
│  • 免上课直接归档 & 多篇笔记串联复盘（(L3) ksks-digest）：                                         │
│      - 自读论文直接整理入库，或串联多篇笔记提炼对课题的启发 ──▶ research/knowledge/insights.md     │
└────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. 跨平台、启动韧性与沟通规范

### 2.1 Agent Skills 规范规则（强制）
1. **扁平单层发现**：每个技能**必须**采用扁平单层目录 `<skills-root>/ksks-<name>/SKILL.md`。OMP 与 Antigravity 均仅扫描一层目录深度。
2. **禁止嵌套 `SKILL.md` 文件**：**绝不**在 `references/`、`scripts/`、`assets/` 或 `tests/` 内放置任何名为 `SKILL.md` 的文件（防止被递归扫描器误识别）。
3. **严格封闭的 Frontmatter**：**仅**使用标准字段：`name`、`description`、`license`、`metadata`。零厂商专有字段。
   - `name`：小写 `^ksks-[a-z0-9-]+$`，与父目录名完全一致。
   - `description`：英文，120–300 字符（校验允许范围 80–350 字符），使用自然学术表述（不含内部 `L0`–`L4` 代号），明确说明**做什么**、**何时触发**以及**何时不触发**。
4. **自包含技能目录**：**绝不**在任何 `SKILL.md` 中使用 `../` 相对路径。通用 Markdown 参考文档与共享 Python 辅助脚本以 `shared/` 作为唯一事实来源（SSOT），并通过 `scripts/sync_shared.py` 预生成至各个技能自身的 `references/` 与 `scripts/` 目录中。
5. **内联核心契约与第 1 轮零 `references/` 读取**：
   - 每个 `SKILL.md`（<= 400 行）均内联其核心治理规则与规范文件模板，确保 **Turn 1 绝不会阻塞在 `read_file("references/...")` 上**。
   - `references/*.md` 仅作为按需查阅的深度参考资料。若沙箱或跨目录软链接规则阻止读取 `references/*.md`，Agent 会立即依据内联契约继续执行，不重试、不卡顿。
6. **零报错工作区探测与平滑阶段衔接**：
   - 技能会先检查项目根目录，再去探测 `research/` 或 `experiments/`，从而彻底消除在全新空目录下产生冗余 `No such file or directory` 报错的问题。
   - 若用户调用了相邻阶段的技能（例如第 1 天带着原始灵感直接调用 `ksks-design`），技能会在第 1 轮直接提供实质价值（用不超过 2–3 次聚焦检索核验种子论文，并提出一个澄清问题），同时用一句平实的话温和建议切换到规范阶段技能。
7. **语言与沟通策略（Schema 与对话解耦）**：
   - 所有 `SKILL.md`、`references/*.md` 与 Python 脚本源码均使用清晰的**英文**编写。
   - **自然学术镜像（Natural Academic Mirroring）**：Agent 使用研究者当前活跃语言（例如中文提问时使用简体中文）以及**自然学术语言**进行对话和撰写正文——将内部流程代号（`L0`–`L4`、`Stage A`–`H`、`Phase F1`–`F4`、`RBAC`、`STOP & CONFIRM`、`Graveyard`、`[Literature-Fact]`）**严格保留在磁盘文件中**供 Python 解析器使用，绝不在对话中输出八股术语。
   - **静默文书维护（Silent Clerical Bookkeeping）**：文件日常维护（刷新 `status.md`、在 `literature/index.md` 中登记 `Pxxx`、运行 `ksks_tree_lint.py` 检查、后台更新 `discussion.md`）均静默完成，不输出嘈杂的状态播报（如 *"已索引 P001..."*、*"已更新 status.md..."*）。

### 2.2 Windows + Linux 同步规则
- **编码与换行符**：所有仓库文件与生成的研究产物**必须**使用 **UTF-8（无 BOM）** 与 **LF（`\n`）** 换行符（`.gitattributes` 强制执行 `eol=lf`）。
- **路径分隔符**：写入 Markdown/YAML 产物中的所有路径统一使用 POSIX 正斜杠（`/`）。
- **Python 运行时**：仅使用 Python 3.9+ 标准库（零第三方 `pip` 包），在 Linux/macOS 上通过 `python3` 调用，在 Windows 上通过 `python` 调用；当 Shell 执行受限时提供手动回退方案。

### 2.3 安装路径矩阵（`npx skills` 与 `scripts/install.py`）

| 平台 | Linux 全局路径 | Windows 全局路径 | 备注 |
| :--- | :--- | :--- | :--- |
| **Codex (IDE & CLI)** | `~/.agents/skills/ksks-*` | `%USERPROFILE%\.agents\skills\ksks-*` | Codex 官方用户级技能根目录 |
| **OMP CLI** | `~/.omp/agent/skills/ksks-*` | `%USERPROFILE%\.omp\agent\skills\ksks-*` | `install.py --doctor` 会检查 `~/.omp/agent/config.yml` 中的 `enableAgentsUser: true` 是否导致重复加载 |
| **Antigravity CLI (`agy`)** | `~/.gemini/config/skills/ksks-*` | `%USERPROFILE%\.gemini\config\skills\ksks-*` | 可选参数 `--antigravity-cli-dir` 可指向 `~/.gemini/antigravity-cli/skills/` |
| **项目级本地目录** | `<repo>/.agents/skills/ksks-*` | `<repo>\.agents\skills\ksks-*` | 跨工具通用识别 |

- **推荐使用复制模式（`--copy` / `--mode copy`）**：避免跨隐藏目录软链接（`~/.gemini/... -> ~/.agents/...`）触发 Antigravity CLI（`agy`）的 `read_file` 沙箱保护边界，同时规避 Windows 软链接权限报错。`install.py --doctor` 会自动检测并警告 `~/.gemini/` 下的跨边界软链接。

---

## 3. 仓库目录结构（`kasukasu-research`）

```text
kasukasu-research/
├── README.md                            # 英文 README
├── README.zh-CN.md                      # 简体中文 README
├── DESIGN.md                            # 完整技术规范（v1.1）
├── LICENSE                              # MIT 开源协议
├── .gitattributes                       # 强制在 Windows/Linux 下统一使用 UTF-8 LF
├── .gitignore                           # 推送 GitHub 前过滤本地开发/Agent/试用产物
├── assets/                              # README 配图（ksks01..03.jpeg）
├── shared/                              # 唯一事实来源（仅在此处编辑）
│   ├── references/
│   │   ├── research-protocol.md         # 通用 11 条不变量、RBAC、启动与语气规则
│   │   ├── method-tree-schema.md        # 规范方法树 + 墓园 Schema 与状态机
│   │   └── artifact-schemas.md          # goal、discussion、literature、review、exp 的 Schema
│   └── scripts/
│       ├── ksks_tree_lint.py            # 确定性方法树结构与引用校验器
│       ├── ksks_review_rotate.py        # 将活跃 review.md 安全轮转至冷归档 archive/
│       ├── ksks_exp_snapshot.py         # 分配 exp-NNN、快照方法树、记录 Git 与元数据
│       └── ksks_method_diff.py          # 节点级方法树 Diff + 多变量混杂检测器
├── scripts/                             # 仓库构建、校验与跨平台全局安装器
│   ├── sync_shared.py                   # 将 shared/ 文件同步分发至全部 12 个技能目录
│   ├── validate_skills.py               # 严格的静态规范与跨 Agent 安全性校验器
│   └── install.py                       # 跨平台安装器 + --uninstall + --doctor
├── skills/                              # 12 个自包含、可分发的技能目录
│   ├── ksks-ask/                        # 只读工作流顾问与实时进度路由
│   │   ├── SKILL.md
│   │   └── references/research-protocol.md
│   ├── ksks-mark/                       # 对话中途疑点与论文标记（research/learning/）
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-learn/                      # 新会话小霞霞陪学与实时推演流笔记构建
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-digest/                     # 免上课直接归档笔记与多篇笔记串联反哺主线
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-explore/                    # 目标定界 + 模型 A <-> 模型 B discussion.md 循环
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-design/                     # 整体框架与模块拆解（method-tree.md）
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md}
│   │   └── scripts/ksks_tree_lint.py
│   ├── ksks-refine/                     # 模块与候选方案迭代精炼
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md}
│   │   └── scripts/ksks_tree_lint.py
│   ├── ksks-review/                     # method-tree.md 的只读 7 维度审计
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md, review-checklist.md}
│   │   └── scripts/{ksks_tree_lint.py, ksks_review_rotate.py}
│   ├── ksks-revise/                     # 审查分诊与墓园记录
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md}
│   │   └── scripts/ksks_tree_lint.py
│   ├── ksks-exp-init/                   # 实验计划、忠实代码、映射、冒烟测试与 exp-001
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md, artifact-schemas.md}
│   │   └── scripts/ksks_exp_snapshot.py
│   ├── ksks-exp-analyze/                # 三层故障分诊（Bug vs 协议 vs 方法）
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md, diagnostic-playbook.md}
│   │   └── scripts/{ksks_tree_lint.py, ksks_method_diff.py}
│   └── ksks-exp-revise/                 # 受控节点 Diff 修改与增量 exp-NNN
│       ├── SKILL.md
│       ├── references/{research-protocol.md, method-tree-schema.md}
│       └── scripts/{ksks_method_diff.py, ksks_exp_snapshot.py}
└── tests/
    └── test_scripts.py                  # 覆盖所有辅助脚本、校验器与安装器的单元测试套件
```

---

## 4. 研究项目工作区与规范数据契约

### 4.1 研究项目目录结构（按需创建）

```text
<research-project>/
├── research/
│   ├── status.md                        # 轻量级会话启动状态面板（<= 50 行）
│   ├── research-goal.md                 # 原始想法、研究目标（Draft/Confirmed）、非目标
│   ├── discussion.md                    # 跨模型方向质疑与研究者辩护记录（Open/Resolved）
│   ├── method-tree.md                   # 核心方法树（M-* 节点）+ 失败路线墓园
│   ├── review.md                        # 【热】唯一活跃的方法树审查报告
│   ├── reviews/
│   │   └── archive/                     # 【冷】已结案的历史审查轮次（默认不读取）
│   │       └── review-001.md
│   ├── experiment-plan.md               # 核心假设、基线、算力环境与「节点-代码映射表」
│   ├── knowledge/
│   │   ├── index.md                     # 个人学术资产总目录（汇总概念笔记 K-NNN 与论文精读 Pxxx）
│   │   ├── concepts/                    # 因果推演流人类风格概念/机制笔记（K-001-*.md）
│   │   └── insights.md                  # 由 ksks-digest 串联提炼的平实课题启发（Open / Applied）
│   ├── learning/
│   │   ├── index.md                     # 【热】学习待办队列（Open / In-Progress / Closed）
│   │   └── items/                       # 单条目 L-001-*.md 待学单（已关闭条目保持冷隔离）
│   └── literature/
│       ├── index.md                     # 带核验等级标签的结构化文献索引
│       ├── notes/                       # 仅存放关键论文的深度精读笔记（P001-*.md）
│       └── papers/                      # 可选的本地 PDF / 提取文本
├── experiments/
│   ├── index.md                         # 跨轮次实验总台账
│   └── exp-001/
│       ├── method-snapshot.md           # exp-001 使用的 method-tree.md 精确副本
│       ├── run-meta.yaml                # 实验谱系、Git SHA、运行模式、changed_nodes、状态
│       ├── config.yaml                  # 实际使用的超参数与固定随机种子
│       ├── results/                     # 指标 JSON/CSV、日志摘要、图表
│       └── analysis.md                  # ksks-exp-analyze 生成的结构化诊断报告
└── <research-codebase>/                 # 已有或新建的代码实现
```

### 4.2 跨模型探索契约（`research-goal.md` + `discussion.md`）
1. **`research/research-goal.md`**：
   - Frontmatter：`status: Draft | Confirmed`、`last_updated`、`last_updated_by`。
   - 在 `ksks-explore`（模式 A）中一旦形成初步方向即实时写入为 `status: Draft`，使另一个本地 Agent/模型无需手动复制粘贴即可直接从磁盘读取；仅在用户显式确认后才切换为 `status: Confirmed`。
   - 六个固定章节：`1. Original Idea (Append-Only)`、`2. Confirmed Research Goal (L0)`、`3. Scope & Explicit Non-Goals`（吸收辩论中排除的早期构想与澄清的边界）、`4. Constraints`、`5. Open Questions`（将留存的硬性风险向后传递至 `ksks-design`）、`6. Goal Evolution Log`。
2. **`research/discussion.md`**：
   - Frontmatter：`target: research/research-goal.md`、`status: Open | Resolved`、`last_updated`。
   - 由 `ksks-explore` 在第二意见质疑与辩论模式（模式 B）中**在不修改 `research-goal.md` 的前提下**编写并持续更新，在三个固定章节中记录审查模型的质疑与研究者的反驳：
     - `1. Clarified & Defended Points`（已澄清并成功辩护的要点）
     - `2. Contested Points (Unresolved Disagreements)`（争议焦点与未决分歧：记录质疑、用户辩护与剩余缺口）
     - `3. Open Hard Questions`（待解硬性问题）
   - 切回模型 A（模式 C）后由 `ksks-explore` 自动消费：跳过已解决的辩护要点，独立核查争议主张（既不盲目投降，也不反射性迎合），与用户共同收敛 1–2 个决定性未决问题，更新 `research-goal.md`，并将 `discussion.md` 标记为 `status: Resolved`。

### 4.3 规范方法树 Schema（`research/method-tree.md`）
- **磁盘解析器契约**：`---` frontmatter（`method_version`、`last_updated`、`last_updated_by`、`goal_ref`）、`### M-<id> <Title>`（ID 与 `Layer` 永久解耦）、`- **Layer**: L0|L1|L2|L3|L4`、`- **Status**: Draft|Confirmed|Deferred-To-Exp|Needs-Revision|Deprecated`、`- **Selected**:`、候选标签（`[Proposed]`|`[Selected]`|`[Candidate]`|`[Rejected]`|`[Superseded]`）、`#### Decision Boundaries`、`#### Deferred Experimental Criteria`、`#### Experimental Evidence`、`#### Cross-Dependencies`，以及底部的 `## Dead-Ends & Rejected Decisions (Graveyard)` 表格（`D-001` 等）。
- *（注：`L0`–`L4` 与枚举标签严格作为磁盘解析字段；Agent 与用户对话时将其转化为平实的学术语言。）*

### 4.4 热审查 + 冷归档（`research/review.md`）与实验产物
- **`research/review.md`（热文件）**：专用于 `ksks-review` 对 `research/method-tree.md` 的审计（绝不混用于早期 `explore` 讨论）。已结案轮次通过 `ksks_review_rotate.py` 轮转至 `research/reviews/archive/review-NNN.md`，保持 `R-NNN` 编号单调递增。
- **`research/status.md`（<= 50 行）**、**`research/literature/index.md`**（`Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory`）、**`research/experiment-plan.md`**（含 `Node-to-Code Mapping Table`）、**`experiments/index.md`**、**`experiments/exp-NNN/run-meta.yaml`** 与 **`experiments/exp-NNN/analysis.md`**。

---

## 5. 共享治理协议（`shared/references/research-protocol.md`）

全部 12 个技能强制执行 **11 条硬性不变量**：
1. **研究者决策主权**：未经用户显式确认，绝不锁定主选设计、绝不推进阶段、绝不更改核心框架选择。
2. **严格的基于角色写入隔离（RBAC）**：
   - `ksks-ask` 对整个工作区 100% 只读。
   - `ksks-mark`、`ksks-learn` 与 `ksks-digest` 仅读写 `research/learning/*`、`research/knowledge/*`、`research/literature/*` 与 `research/status.md`，对 `research-goal.md`、`method-tree.md`、`review.md`、`experiments/*` 与业务代码严格只读；主线技能启动时自动查阅 `knowledge/index.md` 与 `insights.md`（`Open` 项）。
   - `ksks-explore` 在主模式下写入 `research-goal.md`（`Draft`/`Confirmed`），在担任第二意见批评者时**仅**写入 `discussion.md`（`Open`）。
   - `ksks-review` 对 `method-tree.md` 与代码库严格只读（仅写入 `review.md` + `status.md`）。
   - `ksks-exp-init` 与 `ksks-exp-revise` 绝不修改 `method-tree.md`。
   - `ksks-exp-analyze` 当故障为 `Implementation-Bug` 时绝不修改 `method-tree.md`。
3. **渐进式追问**：每轮仅讨论一个关键决策或一组紧耦合决策簇，锚定种子论文并控制第 1 轮检索不超过 2–3 次聚焦搜索。
4. **三层文献获取与防幻觉**：学术 MCP / 本地 PDF -> 网页搜索/抓取 -> 诚实离线声明（`[UNVERIFIED]`）。`Unverified-Memory` 绝不能单独作为 `[Selected]` 或 `Blocker` 结论的依据。
5. **认知严谨性**：清晰区分已核验论文事实、数学推导、研究假设与实证日志（对话中使用自然学术语言，磁盘中使用结构化标记）。
6. **负知识记录**：将弃用思路与失效条件记录在 `[Rejected]`/`[Superseded]`、`Graveyard`（`D-NNN`）以及 `research-goal.md`（`Explicit Non-Goals`）中。
7. **冷归档隔离**：绝不主动扫描 `research/reviews/archive/*`。
8. **研究边界保护**：实验失败绝不会暗中缩减 `research-goal.md`。
9. **实现忠实度**：代码与 `[Selected]` 模块保持一致；若规范存在歧义则暂停并向用户确认。
10. **可追溯性与谱系**：每次 `exp-NNN` 均记录 `method-snapshot.md`、`parent_exp`、`code_git_commit`、`changed_nodes`、`multi_variable_warning` 与 `config.yaml`。
11. **语言镜像、自然学术语气与静默文书维护**：使用研究者的语言且杜绝 `L0`–`L4` 行话，保持日常文件维护无感不可见，并将磁盘 Schema 标记保持为规范 ASCII UTF-8 LF。

---

## 6. 12 个 `ksks-*` 技能概览

0. **`ksks-ask`（导航顾问与路由）**：严格只读。用平实直白的语言按问题体量作答；检查实时工作区状态（包括处于 `Open` 状态的 `discussion.md`、`review.md`、`learning/index.md` 与 `knowledge/insights.md`）以推荐下一个技能。
- **`ksks-mark`（对话中途疑点记录）**：在主线对话途中捕获陌生的专业概念、公式或参考文献，当场用 1–2 句平实语言直白简答当前疑问并写入 `research/learning/`（`L-NNN`），不打断研究讨论主线。
- **`ksks-learn`（新会话小霞霞陪学与推演流笔记构建）**：在独立会话中由「中须霞（小霞霞）」导师人设带领攻克 `L-NNN` 或指定论文/概念——边学边将打通的内容实时写入人类友好、无八股模板标题的「因果推演流」笔记（`research/knowledge/concepts/K-NNN-*.md` 与 `research/literature/notes/Pxxx-*.md`），掌握后将 `L-NNN` 置为 `Closed`。
- **`ksks-digest`（免上课直接归档与知识反哺复盘）**：将自读论文或讨论直接整理为推演流知识库笔记，或将多篇已学笔记串联对照主线课题，提炼出平实的研究启发写入 `research/knowledge/insights.md` 供主线技能自动吸收。
1. **`ksks-explore`（目标探索与跨模型辩论）**：
   - *模式 A（主线探索）*：核验种子论文，每轮提一个定界问题，尽早保存实时 `Draft` 版 `research-goal.md`，经用户批准后标记为 `Confirmed`。
   - *模式 B（第二意见质疑与辩论）*：读取 `research-goal.md` 但不修改它，与用户交互式辩论，并持续更新 `research/discussion.md`（`Clarified & Defended` / `Contested` / `Open Hard Questions`）。
   - *模式 C（跨模型收敛）*：读取 `discussion.md`（`Open`），跳过已解决的辩护要点，独立事实核查争议点（不盲目妥协），与用户共同解决 1–2 个决定性问题，将边界与关注点收束进 `research-goal.md`，并将 `discussion.md` 标记为 `Resolved`。
2. **`ksks-design`（方法框架与模块拆解）**：读取 `research-goal.md`（显式回应 `Open Questions`），包含针对带着原始想法过早调用的平滑快车道，收敛整体框架与模块拆解，初始化 `research/method-tree.md`（`v0.1`），并静默运行 `ksks_tree_lint.py`。
3. **`ksks-refine`（模块与算法细节）**：按模块开展候选调研与权衡讨论（`Confirmed` `[Selected]` vs `Deferred-To-Exp`）、跨模块依赖检查，并静默运行 `ksks_tree_lint.py` 校验。
4. **`ksks-review`（只读方法树审计）**：沿 7 个维度（`review-checklist.md`）审计 `research/method-tree.md`，通过 `ksks_review_rotate.py` 轮转已结案轮次，并写入活跃的 `research/review.md`。
5. **`ksks-revise`（审查分诊与修订）**：优先处理破坏前提的阻塞项，独立复核审稿人意见的合理性，优先选择干净的局部修复而非推翻重来，将弃用机制记入 `Graveyard`，并更新 `review.md`。
6. **`ksks-exp-init`（初始实验搭建）**：自动续接的跨会话步骤：从基线与公平性计划（`experiment-plan.md`）到忠实代码实现 + `Node-to-Code Mapping Table`、`ksks_exp_snapshot.py --mode init`（`exp-001`）、冒烟测试、启动确认与结果归档。
7. **`ksks-exp-analyze`（实验故障分诊）**：三层审计（`diagnostic-playbook.md`），先核查代码/配置忠实度与协议公平性，再定位模块级方法局限；将存在 Bug 的运行标为 `invalid` 且不修改 `method-tree.md`；撰写 `experiments/exp-NNN/analysis.md`。
8. **`ksks-exp-revise`（受控增量实验迭代）**：对照 `parent_exp/method-snapshot.md` 运行 `ksks_method_diff.py`，当 `len(changed_nodes) >= 2` 时强制触发单变量归因警告，实施最小化定向修改，生成 `exp-NNN` 快照，执行冒烟测试、启动与归档。

---

## 7. Python 工具链与验收校验

### 7.1 运行时与仓库脚本
- **内置辅助脚本（`shared/scripts/`）**：`ksks_tree_lint.py`、`ksks_review_rotate.py`、`ksks_exp_snapshot.py`、`ksks_method_diff.py`。
- **仓库构建与安装脚本（`scripts/`）**：
  - `sync_shared.py [--check]`: 将 34 个共享参考文档/脚本目标同步至全部 12 个技能目录。
  - `validate_skills.py`：校验 12 个扁平技能、封闭 Frontmatter、零嵌套 `SKILL.md`、零 `../` 引用、本地引用齐全、`<= 400` 行、UTF-8 LF、`py_compile`、零同步漂移及零厂商锁定。
  - `install.py [--target all|codex|omp|antigravity|project] [--mode copy|symlink] [--uninstall] [--doctor]`：跨平台安装器与诊断工具（可检测 OMP `enableAgentsUser` 重复加载与 Antigravity 跨隐藏目录软链接）。

### 7.2 验收检查清单

| 测试 ID | 验证场景 | 通过标准 |
| :--- | :--- | :--- |
| **A1 静态规范** | `python scripts/validate_skills.py` | 退出码 `0`；12 个有效 `ksks-*` 技能；0 个嵌套 `SKILL.md`；0 个 `../` 引用；0 同步漂移；全员 UTF-8 LF |
| **A2 单元测试** | `python -m unittest discover -s tests` | lint、review 轮转、snapshot、diff、校验器、安装器与软链接诊断测试全部通过 |
| **A3 一键 CLI** | `npx skills@latest add . -p --skill '*' --copy -y` | 干净地发现并复制全部 12 个自包含 `ksks-*` 技能 |
| **A4 零报错启动** | 在空目录中调用 `ksks-design` 或 `ksks-explore` | 读取 `references/*` 零 `Permission denied`、零 `No such file or directory`，立即给出有效回复 |
| **A5 跨模型探索** | 用模型 A 起草方向 -> 模型 B 质疑与辩护（`ksks-explore`）-> 切回模型 A | 模型 A 写入 `Draft` 版 `research-goal.md`；模型 B 在不触碰 `research-goal.md` 的前提下写入 `discussion.md`；模型 A 读取 `discussion.md`，跳过已解决要点，解决核心冲突，并将未决风险带入 `Open Questions` |
| **A6 自然语气** | 在 `ksks-ask`、`ksks-explore`、`ksks-design` 中对话 | 使用自然学术语言；对话中零 `L0`–`L4` 术语；零嘈杂的 *"已索引 P001"* 流水账播报 |
| **A7 只读审查与轮转** | 连续运行两次 `ksks-review`（第 1 轮经 `ksks-revise` 结案） | `ksks-review` 未修改 `method-tree.md`；第 1 轮移入 `reviews/archive/review-001.md`；`R-NNN` 编号单调递增 |
| **A8 Bug 与方法分诊** | 将梯度分离（detached-gradient）的失败运行输入 `ksks-exp-analyze` | 分类为 `Implementation-Bug`，标记为 `invalid`，`method-tree.md` 未被修改，路由至 `ksks-exp-revise` |
| **A9 多变量警告** | 在 `method-tree.md` 中修改 2 个节点，运行 `ksks-exp-revise` | `ksks_method_diff.py` 标出 `multi_variable_warning: true`；Agent 暂停并询问是否拆分为消融实验 |
