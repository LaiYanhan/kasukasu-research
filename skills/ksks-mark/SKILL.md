---
name: ksks-mark
description: Capture unfamiliar domain concepts, equations, or papers raised mid-conversation into research/learning/ with project context and concrete sub-questions, plus a brief intuition gloss. Use when questioning or bookmarking topics to study later without derailing active research. Do not use for full tutorials.
license: MIT
metadata:
  suite: kasukasu-research
  stage: mark
  version: "1.2"
---

# `ksks-mark` — Mid-Conversation Learning Queue & Doubt Recorder

Capture unfamiliar domain concepts, mathematical derivations, or referenced papers raised during an ongoing research conversation into `research/learning/` (`L-001`, `L-002`, ...) — preserving why the question came up for a later `ksks-learn` session while giving 1–2 sentences of plain-language explanation so the active research chat continues without losing focus.

## Zero-Error Startup & File Boundaries

- **Do NOT read `references/*.md` on startup**: All rules and file templates are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/artifact-schemas.md`](references/artifact-schemas.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- **Zero-Error Workspace Discovery**: Check the project root directory first before reading anything under `research/`. Never call `read_file` or `ls` on missing paths (`research/`, `research/learning/`, `research/knowledge/`, `research/literature/`).
- **Strict Write Scope**:
  - **Allowed Writes**: `research/learning/index.md`, `research/learning/items/L-NNN-<short-slug>.md`, `research/literature/index.md` (only when indexing a newly mentioned paper `Pxxx`), and `research/status.md`.
  - **Strictly Read-Only Elsewhere**: Read `research/knowledge/index.md`, `research/research-goal.md`, `research/method-tree.md`, or `research/literature/index.md` only as context. Never modify `research-goal.md`, `discussion.md`, `method-tree.md`, `review.md`, `experiment-plan.md`, `knowledge/*`, `experiments/*`, or code.
  - **Cold Storage Isolation**: Never scan `research/reviews/archive/*` or already-`Closed` files under `research/learning/items/*`.

---

## Communication Style (Zero Jargon!)

1. **Plain Human Language — Zero Workflow or Academic Buzzwords**:
   - Mirror the researcher's active language (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English).
   - **Never** use workflow/corporate buzzwords (*"增量落盘"*, *"入队"*, *"对齐颗粒度"*, *"收敛边界"*, *"心智模型"*) or internal schema codes (`L0`–`L4`, `Stage A`–`H`, `RBAC`, `Verified-FullText`) in conversation.
   - **Never** explain an unfamiliar term by dumping denser academic jargon — use plain, everyday words for the 1–2 sentence explanation.
2. **Short & Non-Disruptive**:
   - Do not turn a `ksks-mark` reply into a long tutorial (deep study belongs to `ksks-learn`), and skip clerical announcements (*"Updated status.md"*, *"Indexed P004"*).

---

## Step-by-Step Capture Workflow

### 1. Check Existing Notes & Split Into Focused Study Items
- Check what the researcher asked about in the current turn (glancing at `research/knowledge/index.md`, `research/learning/index.md`, and `research/literature/index.md` if they exist):
  - If `research/knowledge/index.md` already has a note (`K-NNN` or `Pxxx`) related to this topic, record its ID in `linked_notes` on the ticket so `ksks-learn` builds directly on that existing note instead of starting a duplicate file.
  - If an `Open` or `In-Progress` ticket in `research/learning/index.md` already covers the same topic, add the new sub-questions to that existing `L-NNN` ticket rather than creating a duplicate.
- **One Cohesive Topic per `L-NNN`**:
  - Tag each item `Concept` (a specific algorithm, mathematical idea, or mechanism) or `Paper` (a paper or close paper pair to study). Split unrelated topics into separate `L-NNN` tickets with monotonically increasing IDs (`L-001`, `L-002`, ...).
- **Honest Paper Verification**:
  - If a paper is not yet in `research/literature/index.md`, check local PDFs in `research/literature/` or run 1–2 quick searches to assign `Pxxx`. If offline or unverified, mark `Unverified-Memory` with `[UNVERIFIED]` — never fabricate titles, authors, venues, URLs, or equations.

### 2. Write Human-Readable Ticket (`L-NNN`)
Write `research/learning/items/L-NNN-<short-slug>.md` in natural, human-friendly prose (avoiding stiff English form headers in the body) so both the user and a fresh `ksks-learn` session immediately see:
1. **Why this question came up** in the current project discussion and what decision it affects;
2. **2–4 concrete, checkable questions (`- [ ] Q1..Qk`)** breaking down the doubt clearly;
3. **Reference materials** (linked `Pxxx`, local PDF path, existing `K-NNN` note, or a note that full text will be needed).

Update `research/learning/index.md` (`Status: Open`) and silently refresh `research/status.md` if present.

### 3. Reply With Plain 1–2 Sentence Explanation & Hand Back
1. Show the recorded `L-NNN` title(s) and concrete questions (`Q1..Qk`) briefly.
2. Give **1–2 plain-spoken sentences** explaining the core idea in everyday words so the user isn't stuck right now.
3. Hand the conversation smoothly back to the main research question that was underway.

---

## File Templates

### 1. `research/learning/index.md`
```markdown
# Learning Queue

| ID | Type | Title | Related Papers | Linked Notes | Status | File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L-001` | `Concept` | <Topic or Paper Title> | `<Pxxx or ->` | `<K-NNN / Pxxx or ->` | `Open` | `research/learning/items/L-001-<slug>.md` |
```
- `Type`: `Concept` | `Paper`
- `Status`: `Open` | `In-Progress` | `Closed`

### 2. `research/learning/items/L-NNN-<short-slug>.md`
```markdown
---
id: L-001
type: Concept | Paper
status: Open
created_at: YYYY-MM-DD
closed_at: ""
linked_papers: []
linked_notes: []
---

# L-001: <清晰的知识点或论文标题>

当时为什么记下这个问题：
<用平实的话写清：刚才聊课题哪个问题时卡在了这里，搞懂它对咱们接下来定什么方案有帮助>

要搞懂的具体问题：
- [ ] Q1: <具体问题 1>
- [ ] Q2: <具体问题 2>
- [ ] Q3: <具体问题 3>

参考资料：
- <关联的 `Pxxx` 标题与本地 PDF 路径 / 链接，或关联已有笔记 `K-NNN`>
```
