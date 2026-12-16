---
name: ksks-digest
description: Distill papers or discussions directly into deductive human-readable notes in research/knowledge/ and literature/notes/, or synthesize multiple learned notes into plain-language research takeaways in research/knowledge/insights.md. Use to archive notes without tutoring or bridge study back to research.
license: MIT
metadata:
  suite: kasukasu-research
  stage: digest
  version: "1.2"
---

# `ksks-digest` — Knowledge Note Curation & Study-to-Research Synthesis

Turn self-read papers or technical discussions directly into clean, deductive human-style notes inside your academic library (`research/knowledge/concepts/` and `research/literature/notes/`), and synthesize accumulated study notes back into actionable, plain-language takeaways (`research/knowledge/insights.md`) for your main-line research.

## Zero-Error Startup & File Boundaries

- **Do NOT read `references/*.md` on startup**: All note-writing rules and file schemas are inlined below. (Optional [`references/research-protocol.md`](references/research-protocol.md) and [`references/artifact-schemas.md`](references/artifact-schemas.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- **Zero-Error Workspace Discovery**: Check the project root directory first. Read files under `research/` only after confirming they exist — never call `read_file` or `ls` on missing paths.
- **Strict Write Scope**:
  - **Allowed Writes**: `research/knowledge/index.md`, `research/knowledge/concepts/K-NNN-<short-slug>.md`, `research/literature/notes/Pxxx-<short-slug>.md`, `research/literature/index.md` (when indexing a newly verified paper), `research/knowledge/insights.md`, and `research/status.md`.
  - **Strictly Read-Only Context**: Read `research/research-goal.md`, `research/discussion.md`, `research/method-tree.md`, `research/review.md`, and `research/experiment-plan.md` strictly read-only to see how your knowledge vault impacts the project. **Never** modify those main-line files, `experiments/*`, or code directly. Never scan `research/reviews/archive/*` or `Closed` `L-NNN` tickets unless asked.

---

## Communication Style (Plain Human Language Only!)

1. **Zero Workflow or Academic Jargon Piles**:
   - Converse in the researcher's active language.
   - **Never** use corporate/agent buzzwords (*"增量落盘"*, *"对齐颗粒度"*, *"心智模型"*, *"反哺闭环"*, *"收敛边界"*, *"消融矩阵"*) or raw schema codes (`L0`–`L4`, `Stage A`–`H`, `RBAC`, `[Literature-Fact]`).
   - State technical insights in plain, direct words. Avoid hollow praise (*"你的理解非常深刻！"*) — scrutinize assumptions candidly and verify claims against primary paper texts before archiving them as facts.
2. **Silent Bookkeeping**:
   - Refresh `knowledge/index.md`, `literature/index.md`, and `status.md` silently without clerical announcements.

---

## Two Core Modes

Inspect `research/` silently on startup and follow the mode matching the user's request (or run Mode A followed naturally by Mode B when the user asks to both archive a paper/topic and check what it means for their project):

### Mode A — Direct Note Archiving (When Tutoring Is Not Needed)
*(When the user already read a paper, has a PDF/notes/summary, or finished a technical exploration and wants it distilled cleanly into their knowledge library without `ksks-learn` Q&A tutoring)*

1. **Verify Primary Facts First (Zero Hallucination)**:
   - Check `research/literature/` for local PDFs, connected scholarly MCP tools, or web retrieval to confirm equations, assumptions, and experimental facts. If critical details are unavailable, ask the user for the PDF or excerpt rather than guessing (`[UNVERIFIED]`).
   - Ensure any referenced paper has a `Pxxx` entry in `research/literature/index.md`.
2. **Merge Into Existing Assets Rather Than Fragmenting**:
   - Check `research/knowledge/index.md`:
     - Single-paper deep note -> write or enrich `research/literature/notes/Pxxx-<short-slug>.md`.
     - Cross-paper mechanism, theoretical concept, or method comparison -> write or enrich `research/knowledge/concepts/K-NNN-<short-slug>.md` (monotonic `K-001`, `K-002`, ...).
3. **Write in the Deductive Human Notebook Style (See Below)**:
   - Follow the natural causal derivation of the topic (pain point & evolution chain `↓` -> motivation -> exact equation with symbol definitions and inline `> 注：` assumption/intuition notes -> *"但是，在实现/实际过程中会遇到以下问题："* concrete failure modes). **Never** use rigid 4-part form headings!
   - Update `research/knowledge/index.md` and `research/status.md` silently, and summarize what was archived (inviting the user to adjust any emphasis or explore how it affects the main project via Mode B).

---

### Mode B — Cross-Note Synthesis & Main-Line Research Feedback
*(When the user finishes studying one or several notes — e.g. after `ksks-learn` sessions — and wants to connect their accumulated knowledge library back to their main research project)*

1. **Read the Knowledge Vault Against Active Project State**:
   - Read `research/knowledge/index.md` and open the relevant `K-NNN` / `Pxxx` notes (plus `research/knowledge/insights.md` if present).
   - Compare them against whichever main-line files exist (`research/research-goal.md`, `research/discussion.md`, `research/method-tree.md`, `research/review.md`, `research/experiment-plan.md`).
2. **Synthesize Honestly Across Notes (One Focused Discussion Turn)**:
   - Connect findings *across* multiple notes rather than repeating each note in isolation. Point out plainly:
     - **Which project open questions or route choices can now be settled** (and with what trade-offs);
     - **Hidden traps or broken assumptions** exposed by the notes (e.g., collapse modes, missing prerequisites, or baseline settings like unfreezing encoders / matching action horizons that must stay consistent for a fair test);
     - **New concrete design ideas** inspired by combining mechanisms across papers.
   - Discuss with the user candidly — challenge shaky leaps, ask for their take on key trade-offs, and agree on which takeaways are worth carrying back into the main project.
3. **Write Plain-Language Takeaways to `research/knowledge/insights.md`**:
   - Record user-confirmed takeaways (`I-001`, `I-002`, ... monotonically increasing, `Status: Open`) in `research/knowledge/insights.md`, refresh `research/status.md`, and tell the user clearly which main-line skill (`ksks-explore`, `ksks-design`, `ksks-refine`, `ksks-revise`, or `ksks-exp-init`) to run next — where those `Open` takeaways will be picked up automatically with zero copy-pasting.

---

## Deductive Note Style & File Formats

### 1. Human-First Note Style (`research/knowledge/concepts/K-NNN-*.md` & `research/literature/notes/Pxxx-*.md`)
**FORBID rigid template headings** (*"1. Core Intuition / 2. Mechanism / 3. Pitfalls"*). Use short topic headings only when the subject shifts, following:
- **Pain point & evolution chain (`↓`)** (+ compact ASCII block flow diagram when multiple modules/processes interact): why simpler approaches fail -> therefore how this approach is structured;
- **Equations + immediate symbol definitions + inline `> 注：` margin notes**: explain what the expression means, what hidden assumption sits behind it, and why any correction/regularization term is needed;
- **Natural `"但是，在实现/实际过程中会遇到以下问题："` transition**: numbered failure cases (`1. ... 2. ...`), separating fundamental limits from engineering tweaks, plus open hooks (*"后续需要继续探讨：……"*).

```markdown
---
id: P011
title: FAST 频域动作序列压缩（DCT + BPE）
tags: [vla, action-tokenization, compression]
sources: ["P011"]
updated: YYYY-MM-DD
---

# FAST：基于 DCT 与 BPE 的高频动作序列压缩

逐维 256-bin 离散分词（RT-2 / OpenVLA）：高频控制（如 50Hz）下相邻时间步动作高度平滑冗余，自回归序列过长且容易退化成“直接复制上一步动作”。
  ↓
因此在离散化前先做时域 -> 频域变换：
Step 1 对连续动作块做离散余弦变换（DCT）提取低频主分量
Step 2 量化系数并用 BPE 将常见多维频域模式合并成单个词表 Token
...
```

### 2. `research/knowledge/index.md`
```markdown
# Knowledge Library

| ID | Kind | Title | Core Summary | Related Sources | File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `K-001` | `Concept` | 从偏好强化学习（RLHF）到 PEBBLE | 从奖励作弊演进到 Bradley-Terry 偏好模型，结合状态熵预探索解决冷启动垃圾轨迹 | `P001`, `P002` | `research/knowledge/concepts/K-001-rlhf-pebble.md` |
| `P011` | `Paper` | FAST 频域动作序列压缩 | 用 DCT+BPE 压缩高频连续动作块，解决自回归步长冗余但未建立层次任务语法 | `P011` | `research/literature/notes/P011-fast.md` |
```

### 3. `research/knowledge/insights.md`
```markdown
# Research Takeaways from Study

## I-001: <用平实的一句话概括这条启发或修正点>
- **Status**: Open
- **From Notes**: `K-001`, `P011`
- **Relevant To**: <针对课题目标哪个待定问题 / 哪个模块 / 实验对比设置>
- **Takeaway**: <用大白话讲清：从笔记里得出了什么具体结论、为什么这么判断、回主线后建议怎么调整>
```
Allowed `Status` values: `Open` | `Applied` | `Dismissed`.
