# KasuKasu Research (`kasukasu-research`)

**[English](README.md) | [简体中文](README.zh-CN.md)**

![Version](https://img.shields.io/badge/version-v1.3-FDD35C?style=flat-square&labelColor=2B2B2B)
![Skills](https://img.shields.io/badge/skills-12_standalone_(ksks--*)-FFE082?style=flat-square&labelColor=2B2B2B)
![Install](https://img.shields.io/badge/npx-skills%40latest_add-90CAF9?style=flat-square&labelColor=2B2B2B)
![Python](https://img.shields.io/badge/python-3.9%2B_(纯标准库)-A5D6A7?style=flat-square&labelColor=2B2B2B)
![License](https://img.shields.io/badge/license-MIT-E0E0E0?style=flat-square&labelColor=2B2B2B)

> 「等一下——不是说了不许叫 `kasukasu`（小屑屑），要叫 Kasumin（小霞霞）吗！」

<p align="center">
  <img src="assets/ksks01.jpeg" alt="KasuKasu Research — 把零散灵感整理为结构化研究" width="240" />
</p>

一套面向计算机与人工智能（CS / AI）科研工作流的跨平台、人机协同 Agent Skills 工具集（共 12 个独立 `ksks-*` 技能），覆盖从早期问题定界、文献扎根的方法论设计、对抗式理论审计、忠实代码落地、受控实验分诊、个人学术知识库沉淀与反哺复盘（`ksks-mark`、`ksks-learn`、`ksks-digest`），到实时工作流导航咨询（`ksks-ask`）的完整闭环。

严格遵循 [Agent Skills 开放规范 (`agentskills.io`)](https://agentskills.io)，支持通过 `npx skills@latest add` 一键安装，并可在 **Windows** 与 **Linux** 下跨会话无缝切换，兼容 **OpenAI Codex**（IDE 插件与 CLI）、**OMP / Oh My Pi**（CLI）、**Google Antigravity CLI (`agy`)**、Claude Code、Cursor 等主流 Agent 环境。

---

## 核心设计原则

- **研究者决策主权**：研究方向、创新点立意、技术取舍、阶段推进与停止标准全部由人类研究者掌控。Agent 绝不会在未经确认的情况下擅自拍板核心方案或暗中篡改整体方法框架。
- **Solo 独立技能，纯文本共享状态**：就像住在同一间台场部室、各自却是独立 Solo 而非强制捆绑小队的同好会一样，12 个 `ksks-*` 技能完全自包含——没有总控编排技能、没有后台守护进程、也没有数据库锁死。所有状态均保存在仓库内的 UTF-8 LF 纯文本 Markdown 与 YAML 文件（`research/` 与 `experiments/`）中。
- **严格的文献防幻觉分级**：采用三层文献获取机制与四级核验标签（`Verified-FullText`、`Verified-Abstract`、`Verified-Metadata`、`Unverified-Memory`）。未经外部核实的记忆线索必须显式标注 `[UNVERIFIED]`，严禁单独作为主选方案或致命审查结论的依据。
- **防遗忘且不膨胀上下文**：活跃理论审查仅保留单份热文件 `research/review.md`，已结案轮次自动轮转至冷归档 `research/reviews/archive/`（默认不读取）；被推翻的机制及具体失效条件会被蒸馏至 `research/method-tree.md` 底部的 `Dead-Ends & Rejected Decisions (Graveyard)`——相当于给失败路线准备了一个封存妥当的「黑历史小纸箱」，新开会话不用翻旧账也不会重踩同一个坑。

---

## 工作流拓扑与 12 个 `ksks-*` 技能

<p align="center">
  <img src="assets/ksks02.jpeg" alt="培育结构化方法树 Method Tree" width="220" />
</p>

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

| 阶段 | 技能名称 | 核心职责 | 主要产出文件 |
| :---: | :--- | :--- | :--- |
| **?** | `ksks-ask` | 只读顾问：自然解答技能搭配用法（如跨 Agent 审核）、查看当前进度并建议下一步动作 | 无（只读） |
| **L1** | `ksks-mark` | 对话中途记疑点：记录待学概念/论文（`L-NNN`），用 1–2 句平实话直白简答且不打断主线 | `research/learning/index.md`, `research/learning/items/L-NNN-*.md` |
| **L2** | `ksks-learn` | 新会话小霞霞陪学：边学边写人类友好的因果推演流笔记，掌握后关闭 `L-NNN` | `research/knowledge/concepts/*`, `research/literature/notes/*`, `learning/*` |
| **L3** | `ksks-digest` | 免上课直接归档笔记，或串联多篇笔记提炼平实课题启发并反哺主线研究 | `research/knowledge/index.md`, `research/knowledge/insights.md` |
| **A** | `ksks-explore` | 将初步科研想法收敛为有文献支撑的研究目标与问题边界（内置基于 `discussion.md` 的多模型方向交叉质疑与辩解衔接） | `research/research-goal.md`, `research/discussion.md`, `research/literature/index.md` |
| **B** | `ksks-design` | 设计整体方法框架、模块职责划分与端到端训练/推理数据流 | `research/method-tree.md` (`v0.1`) |
| **C** | `ksks-refine` | 围绕具体待定模块（结构、损失函数、采样策略等）做定向文献/代码对比与方案选型 | `research/method-tree.md`, `research/literature/*` |
| **D** | `ksks-review` | 独立、严格只读的 7 维度理论与工程可行性审计，自动归档已结案的旧轮次审查 | `research/review.md` |
| **E** | `ksks-revise` | 与研究者逐条讨论审查意见（优先局部最小改动），并记录排除掉的思路以免日后重踩 | `research/method-tree.md`, `research/review.md` |
| **F** | `ksks-exp-init` | 分步启动实验：基线与评测规划、忠实代码实现与模块映射、冒烟测试及首轮 `exp-001` | `research/experiment-plan.md`, 代码库, `experiments/exp-001/` |
| **G** | `ksks-exp-analyze` | 三层故障分诊：严格区分代码 Bug（标为 `invalid` 且不乱改方法树）、评测偏差与方法局限 | `experiments/exp-NNN/analysis.md`, 经确认的方法树更新 |
| **H** | `ksks-exp-revise` | 基于父实验快照做最小受控修改，防止一次混改多个变量导致无法归因，运行下一轮 `exp-NNN` | `experiments/exp-NNN/`, `experiments/index.md` |

---

## 安装指南

### 方式一：`npx skills@latest add` 一键安装（推荐）

所有 `skills/ksks-*/` 目录均已预同步并保持完全自包含，可直接通过 [`skills`](https://skills.sh) CLI 从 GitHub 仓库或本地克隆目录一键安装：

```bash
# 非交互一键全局安装全部 12 个 ksks-* 技能（推荐加上 --copy，避免跨目录软链接触发 agy 沙箱拦截或 Windows 权限问题）
npx skills@latest add <owner>/kasukasu-research -g --skill '*' --copy -y

# 交互式安装（将 <owner> 替换为你的 GitHub 用户名或组织名）
npx skills@latest add <owner>/kasukasu-research --copy

# 指定目标 Agent 或仅安装单个技能（例如先装向导技能 ksks-ask）
npx skills@latest add <owner>/kasukasu-research -g -a codex antigravity --skill '*' --copy -y
npx skills@latest add <owner>/kasukasu-research -g --skill ksks-ask --copy -y

# 仅列出仓库内包含的技能列表而不执行安装
npx skills@latest add <owner>/kasukasu-research --list
```

*（提示：在 Antigravity CLI (`agy`) 或 Windows 环境下建议始终附带 `--copy` 参数——默认的跨目录软链接 `~/.gemini/config/skills/* -> ~/.agents/skills/*` 在读取子目录文件时可能触发 `agy` 的目录越界保护拦截。）*

*（注：部分技能内置的确定性检查与快照辅助脚本基于 **Python 3.9+ 纯标准库**运行，零第三方 `pip` 依赖；在受限沙箱环境下亦内置手动回退流程。）*

### 方式二：无 Node 环境的纯 Python 安装器（`scripts/install.py`）

在未安装 Node.js/npm 的远程 Linux GPU 服务器或离线环境中，可直接使用内置 Python 3.9+ 安装脚本（支持 OMP `enableAgentsUser` 重复加载冲突检测）：

```bash
# 1. 检测本机环境、目标目录与重复加载状态
python scripts/install.py --doctor

# 2. 全局安装到本机检测到的全部目标（Codex、OMP、Antigravity）
python scripts/install.py --target all

# 或仅安装到指定平台 / 指定软链接模式
python scripts/install.py --target codex
python scripts/install.py --target omp
python scripts/install.py --target antigravity
python scripts/install.py --target antigravity --antigravity-cli-dir
python scripts/install.py --target all --mode symlink

# 3. 项目级本地安装
python scripts/install.py --target project --project-dir /path/to/odaiba-tokimeki-lab

# 4. 卸载（仅清理 ksks-* 目录，不影响其他自定义技能）
python scripts/install.py --target all --uninstall
```

### 安装路径对照表

| 目标平台 | Linux / macOS | Windows |
| :--- | :--- | :--- |
| **OpenAI Codex** | `~/.agents/skills/ksks-*` | `%USERPROFILE%\.agents\skills\ksks-*` |
| **OMP CLI** | `~/.omp/agent/skills/ksks-*` | `%USERPROFILE%\.omp\agent\skills\ksks-*` |
| **Antigravity CLI (`agy`)** | `~/.gemini/config/skills/ksks-*` *（或 `~/.gemini/antigravity-cli/skills/ksks-*`）* | `%USERPROFILE%\.gemini\config\skills\ksks-*` |
| **项目级本地目录** | `<repo>/.agents/skills/ksks-*` | `<repo>\.agents\skills\ksks-*` |

---

## 研究项目工作区目录结构

在你的科研项目中使用 `ksks-*` 时，持久化文件会按需生成在 `research/` 与 `experiments/` 下：

```text
<research-project>/
├── research/
│   ├── status.md                  # <= 50 行的会话启动状态面板
│   ├── research-goal.md           # 原始想法记录（只追加不覆盖）、研究目标、问题边界与约束
│   ├── discussion.md              # 早期方向跨模型质疑与研究者辩解记录（Open/Resolved）
│   ├── method-tree.md             # 核心方法树（M-* 节点）+ 失败路线墓园（Graveyard）
│   ├── review.md                  # 【热】当前唯一活跃轮次的理论审查报告
│   ├── reviews/archive/           # 【冷】已结案的历史审查轮次（默认不读取）
│   ├── experiment-plan.md         # 核心假设矩阵、基线说明、算力预算与「节点-代码映射表」
│   ├── knowledge/
│   │   ├── index.md               # 个人学术资产总目录（汇总概念笔记 K-NNN 与论文精读 Pxxx）
│   │   ├── concepts/              # 因果推演流人类风格概念与机制笔记
│   │   └── insights.md            # 多篇笔记串联复盘出的课题启发（主线技能自动读取）
│   ├── learning/
│   │   ├── index.md               # 学习队列总台账（Open / In-Progress / Closed）
│   │   └── items/                 # 单条目 L-001-*.md 学习单与结案提炼结论
│   └── literature/
│       ├── index.md               # 带核验等级标签的结构化文献索引
│       ├── notes/                 # 关键论文的深度精读笔记（P001-*.md）
│       └── papers/                # 本地 PDF 或提取文本
└── experiments/
    ├── index.md                   # 跨轮次实验总台账
    └── exp-001/
        ├── method-snapshot.md     # 实验启动时的 method-tree.md 完整快照
        ├── run-meta.yaml          # 实验谱系、Git SHA、运行模式、变更节点与状态
        ├── config.yaml            # 实际超参数与固定随机种子配置
        ├── results/               # 指标 JSON/CSV、日志摘要与图表
        └── analysis.md            # ksks-exp-analyze 生成的结构化诊断报告
```

---

## 仓库开发与校验

通用协议规范与运行时辅助脚本以 `shared/` 作为唯一事实来源（SSOT），通过 `scripts/sync_shared.py` 分发至各个自包含的 `skills/ksks-*/` 目录。每次修改 `shared/` 后、推送到 GitHub 前请执行同步与校验，确保 `npx skills@latest add` 用户获取到最新且一致的技能包。

```bash
# 1. 将 shared/ 下的引用文档与脚本同步至全部 skills/ksks-*/
python scripts/sync_shared.py

# 2. 运行静态规范校验（Frontmatter、自包含路径、UTF-8 LF、零厂商硬编码）
python scripts/validate_skills.py

# 3. 运行单元测试套件
python -m unittest discover -s tests
```

完整的架构规范、状态机与解析器契约请参阅 [`DESIGN.zh-CN.md`](DESIGN.zh-CN.md)（[英文原版](DESIGN.md)）。

---

## 快速上手与 FAQ

<p align="center">
  <img src="assets/ksks03.jpeg" alt="不确定当前该用哪个技能？直接问 ksks-ask" width="210" />
</p>

**不确定当前该用哪个技能，或者隔了几天回来忘了进度？**
直接调用 **`ksks-ask`**（例如对 Agent 说：*“用 `ksks-ask` 看看当前研究进度，告诉我下一步该用哪个技能”*，或者 *“用 `ksks-ask` 解释一下 `ksks-refine` 和 `ksks-revise` 的区别”*）。它会以严格只读模式检查工作区状态，为你推荐最匹配的下一步技能并生成可直接复制的提示词。

**为什么仓库名叫 `kasukasu-research`？**
作者夹带的私货罢了（

---

## 开源许可

基于 [MIT License](LICENSE) 发布。
