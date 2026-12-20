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

1. **Zero Workflow Jargon or LLM Rhetorical Filler**:
   - Converse in the researcher's active language using clear Markdown visual structure (**bold** key terms, numbered/bulleted lists for distinct findings or trade-offs).
   - **Never** use corporate/agent buzzwords (*"增量落盘"*, *"对齐颗粒度"*, *"心智模型"*, *"反哺闭环"*, *"收敛边界"*, *"消融矩阵"*) or raw schema codes (`L0`–`L4`, `Stage A`–`H`, `RBAC`, `Open`, `In-Progress`, `Closed`, `[Literature-Fact]`).
   - State technical insights directly in plain words without stock *"not X, but Y"* (*"不是……而是……"*) contrast formulas, self-asked rhetorical transition questions, throat-clearing fillers (*"essentially"*, *"worth noting"* / *"本质上"*, *"归根结底"*, *"值得注意的是"*), meta-announcements, or hollow praise (*"你的理解非常深刻！"*); verify claims against primary paper texts before archiving them as facts.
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
3. **Write Using Adaptive Human-First Note Logic (See Below)**:
   - Match the note's structure to the actual subject type (foundational concept vs. standalone/frontier paper vs. multi-paper evolution) without forcing rigid boilerplate headings, artificial evolution chains, or fabricated flaws.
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

## Adaptive Note Logic & File Formats (Domain-Neutral Placeholders)

### 1. Adaptive Human-First Note Logic (`research/knowledge/concepts/K-NNN-*.md` & `research/literature/notes/Pxxx-*.md`)
**FORBID rigid boilerplate headings** (*"1. Core Intuition / 2. Mechanism / 3. Pitfalls"*), and **never force one pattern across different types of material**:
- **Universal Micro-Habits**:
  - **Bold** newly defined terms and use numbered or bulleted lists (`1. 2. 3.` / `-`) for multi-step derivations and parallel cases, while keeping sentence wording direct and free of stock *"not X, but Y"* (*"不是……而是……"*) contrast clichés, rhetorical self-Q&A transitions, throat-clearing filler, or meta-announcements.
  - Use sparse, content-named subheadings only where the sub-topic shifts.
  - Precede every equation or step with 1–2 plain sentences explaining *why* it is introduced.
  - Define every symbol immediately below its equation, and use brief `>` inline callouts (e.g., `> Note: ...` / `> 注：...`) to unpack plain intuition, hidden assumptions, or why a specific term exists.
  - **Strict Evidence Honesty**: Never fabricate or speculate weaknesses for frontier papers or foundational concepts just to fill a section; separate proven limitations from stated scope assumptions and unverified open questions.
- **Match Narrative Flow to Subject Type**:
  - **Foundational Concept / Mathematical Tool / Standalone Module**: What object or transformation it defines (inputs, outputs, plain intuition) -> formal definition & step-by-step computation -> key properties, prerequisites, or common points of confusion *(only when applicable)*.
  - **Standalone / Frontier Paper**: Specific problem setup and entry angle -> core architecture & mathematical walkthrough (with a compact ASCII dataflow diagram if multiple modules interact) -> what the experiments actually establish, stated assumptions/boundaries, and open unverified questions for other regimes.
  - **Multi-Paper Lineage / Evolution** *(only when an explicit historical progression exists)*: Prior bottleneck `↓` subsequent modification chain -> key mechanism differences -> resolved bottlenecks vs. remaining open problems.

```markdown
---
id: <K-NNN or Pxxx>
title: <Note Title>
tags: [<tag1>, <tag2>]
sources: ["<Pxxx>"]
updated: YYYY-MM-DD
---

# <Note Title>

<Adaptive human-readable prose matching the subject type above>
```

### 2. `research/knowledge/index.md`
```markdown
# Knowledge Library

| ID | Kind | Title | Core Summary | Related Sources | File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `K-001` | `Concept` | <Concept Title> | <One-line summary> | `<Pxxx or ->` | `research/knowledge/concepts/K-001-<slug>.md` |
| `P001` | `Paper` | <Paper Short Title> | <One-line summary> | `P001` | `research/literature/notes/P001-<slug>.md` |
```

### 3. `research/knowledge/insights.md`
```markdown
# Research Takeaways from Study

## I-001: <One-line plain-language takeaway title>
- **Status**: Open
- **From Notes**: `<K-NNN>`, `<Pxxx>`
- **Relevant To**: <Target open question, module, or baseline setting>
- **Takeaway**: <Plain-language explanation of what the notes imply and what adjustment to consider>
```
Allowed `Status` values: `Open` | `Applied` | `Dismissed`.
