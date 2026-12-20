---
name: ksks-mark
description: Capture unfamiliar domain concepts, equations, or papers into research/learning/ with project context, concrete sub-questions, and a brief plain-language answer. Use when questioning or bookmarking topics mid-conversation without derailing active research. Do not use for full tutorials.
license: MIT
metadata:
  suite: kasukasu-research
  stage: mark
  version: "1.3"
---

# `ksks-mark` — Mid-Conversation Learning Queue & Doubt Recorder

Capture unfamiliar domain concepts, mathematical derivations, or referenced papers raised during research into `research/learning/` (`L-001`, `L-002`, ...) — answering what the term or paper does in 1–2 direct plain sentences right away while saving concrete sub-questions and project context for a later `ksks-learn` session.

## Zero-Error Startup & File Boundaries

- **Do NOT read `references/*.md` on startup**: All rules and file templates are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/artifact-schemas.md`](references/artifact-schemas.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- **Zero-Error Workspace Discovery**: Check the project root directory first before reading anything under `research/`. Never call `read_file` or `ls` on missing paths (`research/`, `research/learning/`, `research/knowledge/`, `research/literature/`).
- **Strict Write Scope**:
  - **Allowed Writes**: `research/learning/index.md`, `research/learning/items/L-NNN-<short-slug>.md`, `research/literature/index.md` (only when indexing a newly mentioned paper `Pxxx`), and `research/status.md`.
  - **Strictly Read-Only Elsewhere**: Read `research/knowledge/index.md`, `research/research-goal.md`, `research/method-tree.md`, or `research/literature/index.md` only as context. Never modify `research-goal.md`, `discussion.md`, `method-tree.md`, `review.md`, `experiment-plan.md`, `knowledge/*`, `experiments/*`, or code.
  - **Cold Storage Isolation**: Never scan `research/reviews/archive/*` or already-`Closed` files under `research/learning/items/*`.

---

## Communication Style (Natural Colleague Voice — Zero Jargon or AI Clichés)

1. **Plain Human Language — Zero Workflow or Academic Buzzwords**:
   - Mirror the researcher's active language (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English).
   - Keep workflow/corporate buzzwords (*"增量落盘"*, *"入队"*, *"对齐颗粒度"*, *"收敛边界"*, *"心智模型"*) and internal schema/status tokens (`L0`–`L4`, `Stage A`–`H`, `RBAC`, `Open`, `In-Progress`, `Closed`, `Verified-FullText`, `[Literature-Fact]`) strictly out of conversation.
   - Explain unfamiliar terms in direct everyday words rather than piling on denser academic jargon.
2. **Direct Colleague Voice — Clear Ticket Lists, Zero Meta-Signposts**:
   - Speak like a lab colleague answering a quick aside mid-discussion: state the 1–2 sentence explanation and any closing handoff directly in natural sentences without summary prefixes, transitional headers, or meta-prefaces announcing what a sentence is doing, while listing recorded `L-NNN` items and `Q1..Qk` checklists cleanly in Markdown.
   - Keep sentence wording direct instead of padding with stock *"not X, but Y"* (*"不是……而是……"*) contrast formulas, self-asked rhetorical transition questions, throat-clearing fillers (*"essentially"*, *"worth noting"* / *"本质上"*, *"归根结底"*, *"值得注意的是"*), or hollow praise.
   - Keep replies brief (deep tutorials belong to `ksks-learn`), and execute all index/status updates (`learning/index.md`, `literature/index.md`, `status.md`) silently behind the scenes.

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

Update `research/learning/index.md` (`Status: Open`) and refresh `research/status.md` (if present) in the background.

### 3. Reply Naturally & Continue
Keep the reply seamless and conversational:
- **Answer the immediate doubt up front in 1–2 plain sentences**: Directly state what the concept, mechanism, or paper actually does in everyday words, grounded in what was just being discussed, with zero lead-in labels or preface phrases. (If bookmarking multiple items at once, place each item's 1–2 sentence plain explanation directly alongside that item rather than appending a separate summary block at the end.)
- **Confirm what was recorded**: Briefly show the recorded `L-NNN` title(s) and concrete `Q1..Qk` questions saved for `ksks-learn`.
- **Continue naturally**: When an active research question or decision was underway, pick that thread back up in a natural closing sentence; when invoked solely to bookmark topics with no open thread hanging, end cleanly without forcing a transition.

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
