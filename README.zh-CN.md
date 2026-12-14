# KasuKasu Research (`kasukasu-research`)

**[English](README.md) | [简体中文](README.zh-CN.md)**

![Version](https://img.shields.io/badge/version-v1.0-FDD35C?style=flat-square&labelColor=2B2B2B)
![Skills](https://img.shields.io/badge/skills-8_standalone_(ksks--*)-FFE082?style=flat-square&labelColor=2B2B2B)
![Spec](https://img.shields.io/badge/spec-agentskills.io-90CAF9?style=flat-square&labelColor=2B2B2B)
![Python](https://img.shields.io/badge/python-3.9%2B_(纯标准库)-A5D6A7?style=flat-square&labelColor=2B2B2B)
![License](https://img.shields.io/badge/license-MIT-E0E0E0?style=flat-square&labelColor=2B2B2B)

> 「等一下——不是说了不许叫 `kasukasu`（霞霞），要叫 Kasumin（小霞霞）吗！」

一套面向计算机与人工智能（CS / AI）科研工作流的跨平台、人机协同 Agent Skills 工具集（共 8 个独立 `ksks-*` 技能），覆盖从早期问题定界、文献扎根的方法论设计、对抗式理论审计，到忠实代码落地与受控实验分诊的完整闭环。

严格遵循 [Agent Skills 开放规范 (`agentskills.io`)](https://agentskills.io)，支持在 **Windows** 与 **Linux** 下跨会话无缝切换，兼容 **OpenAI Codex**（IDE 插件与 CLI）、**OMP / Oh My Pi**（CLI）以及 **Google Antigravity CLI (`agy`)**。

---

## 核心设计原则

- **研究者决策主权（`STOP & CONFIRM`）**：研究方向、创新点立意、技术取舍、阶段推进与停止标准全部由人类研究者掌控。Agent 绝不会在未经确认的情况下擅自锁定 `[Selected]` 方案或暗中修改 `L0`–`L2` 决策。
- **Solo 独立技能，纯文本共享状态**：就像住在同一间台场部室、各自却是独立 Solo 而非强制捆绑小队的同好会一样，8 个 `ksks-*` 技能完全自包含——没有总控编排技能、没有后台守护进程、也没有数据库锁死。所有状态均保存在仓库内的 UTF-8 LF 纯文本 Markdown 与 YAML 文件（`research/` 与 `experiments/`）中。
- **严格的文献防幻觉分级**：采用三层文献获取机制与四级核验标签（`Verified-FullText`、`Verified-Abstract`、`Verified-Metadata`、`Unverified-Memory`）。未经外部核实的记忆线索必须显式标注 `[UNVERIFIED]`，严禁单独作为主选方案或致命审查结论的依据。
- **防遗忘且不膨胀上下文**：活跃理论审查仅保留单份热文件 `research/review.md`，已结案轮次自动轮转至冷归档 `research/reviews/archive/`（默认不读取）；被推翻的机制及具体失效条件会被蒸馏至 `research/method-tree.md` 底部的 `Dead-Ends & Rejected Decisions (Graveyard)`——相当于给失败路线准备了一个封存妥当的「黑历史小纸箱」，新开会话不用翻旧账也不会重踩同一个坑。

---

## 工作流拓扑与 8 个 `ksks-*` 技能

```text
[准备阶段]
  (A) ksks-explore  ──▶  (B) ksks-design  ──▶  (C) ksks-refine
   目标定界与文献摸底     方法主干 (L1/L2)      节点精炼与候选对比
                                                        │
                    ┌───────────────────────────────────┘
                    ▼
[理论循环]      (D) ksks-review  ◀──────────────▶  (E) ksks-revise
                只读独立理论审计                    最小冲击层级修订 +
                (热 review.md + 冷 archive/)        失败路线蒸馏 (Graveyard)
                    │
                    ▼ (研究者确认进入实验阶段)
[实验启动]      (F) ksks-exp-init  (跨会话阶段门控 F1→F2→F3→F4)
                    │
                    ▼
[实验循环]      (G) ksks-exp-analyze  ◀──────────▶  (H) ksks-exp-revise
                Bug vs 协议 vs 方法三层分诊         受控节点 Diff 与增量实验
                    │
                    └──▶ (若触及 L1/L2 核心机制变更：先嵌套 D ↔ E 再执行 H)
```

| 阶段 | 技能名称 | 核心职责 | 主要产出文件 |
| :---: | :--- | :--- | :--- |
| **A** | `ksks-explore` | 将初步科研想法收敛为有文献支撑的 `L0` 研究目标、明确非目标与现实约束 | `research/research-goal.md`, `research/literature/index.md` |
| **B** | `ksks-design` | 设计 `L1`/`L2` 方法论主干、模块职责边界与端到端数据流 | `research/method-tree.md` (`v0.1`) |
| **C** | `ksks-refine` | 针对单个 `L2`/`L3`/`L4` 节点开展定向文献/参考代码调研与候选方案权衡 | `research/method-tree.md`, `research/literature/*` |
| **D** | `ksks-review` | 独立、严格只读的 7 维度理论与工程可行性审计，并自动轮转旧轮次审查 | `research/review.md`（历史轮次移入 `reviews/archive/`） |
| **E** | `ksks-revise` | 按 `L4 → L0` 最小冲击原则分诊审查问题，并将弃用思路蒸馏至 Graveyard | `research/method-tree.md`, `research/review.md` |
| **F** | `ksks-exp-init` | 跨会话 F1–F4 门控：基线规划、忠实代码实现与节点映射、冒烟测试及 `exp-001` | `research/experiment-plan.md`, 代码库, `experiments/exp-001/` |
| **G** | `ksks-exp-analyze` | 三层故障分诊：严格区分代码 Bug（标为 `invalid` 且不改方法树）、协议偏差与方法局限 | `experiments/exp-NNN/analysis.md`, 经确认的方法树更新 |
| **H** | `ksks-exp-revise` | 基于父实验快照 Diff 实施最小代码/配置修改，带多变量混杂警告门控并运行下一轮 `exp-NNN` | `experiments/exp-NNN/`, `experiments/index.md` |

---

## 环境要求与安装指南

仅依赖 **Python 3.9+** 标准库（零第三方 `pip` 依赖）。

### 1. 检测本机环境与目标路径（`--doctor`）

```bash
python scripts/install.py --doctor
```

### 2. 全局安装（默认：`--mode copy`）

```bash
# 安装到本机检测到的全部全局目标（Codex、OMP、Antigravity）
python scripts/install.py --target all

# 或仅安装到指定平台
python scripts/install.py --target codex
python scripts/install.py --target omp
python scripts/install.py --target antigravity

# 可选：指定安装到 ~/.gemini/antigravity-cli/skills
python scripts/install.py --target antigravity --antigravity-cli-dir

# 可选：Linux / macOS 下使用软链接模式安装
python scripts/install.py --target all --mode symlink
```

### 3. 项目级本地安装（可选）

```bash
python scripts/install.py --target project --project-dir /path/to/odaiba-tokimeki-lab
```

### 4. 卸载

仅清理 `ksks-*` 目录，不会影响同目录下的其他用户自定义技能：

```bash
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
│   ├── research-goal.md           # 原始想法记录（只追加不覆盖）、L0 目标、非目标与约束
│   ├── method-tree.md             # 核心方法树（M-* 节点）+ 失败路线墓园（Graveyard）
│   ├── review.md                  # 【热】当前唯一活跃轮次的理论审查报告
│   ├── reviews/archive/           # 【冷】已结案的历史审查轮次（默认不读取）
│   ├── experiment-plan.md         # 核心假设矩阵、基线说明、算力预算与「节点-代码映射表」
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

通用协议规范与运行时辅助脚本以 `shared/` 作为唯一事实来源（SSOT），通过 `scripts/sync_shared.py` 分发至各个自包含的 `skills/ksks-*/` 目录，保证单个技能内不含任何 `../` 跨目录引用。

```bash
# 1. 将 shared/ 下的引用文档与脚本同步至全部 skills/ksks-*/
python scripts/sync_shared.py

# 2. 运行静态规范校验（Frontmatter、自包含路径、UTF-8 LF、零厂商硬编码）
python scripts/validate_skills.py

# 3. 运行单元测试套件
python -m unittest discover -s tests
```

完整的架构规范、状态机与解析器契约请参阅 [`DESIGN.md`](DESIGN.md)。

---

## FAQ

**为什么仓库名叫 `kasukasu-research`？**
官方解释是 `ksks` 作为四字母命名空间前缀足够简短，在 Codex、OMP 和 Antigravity 的启动目录里既醒目又省 Token。至于私底下的解释——如果台场某位印象色是浅黄色的同好会（自称）部长问起来，请务必一口咬定 `ksks` 是 *Kasumin* 的缩写；当然，就算是再充满「心动（Tokimeki）」的可爱点子，上了 `ksks-review` 也一样得老老实实过数学推导和文献核验，没得走后门。

---

## 开源许可

基于 [MIT License](LICENSE) 发布。
