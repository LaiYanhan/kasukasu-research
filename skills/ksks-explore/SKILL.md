---
name: ksks-explore
description: Transform a vague CS/AI research idea into a literature-grounded research goal with explicit scope and non-goals in research/research-goal.md. Use when scoping a new research topic or revising problem boundaries. Do not use for coding, debugging, or hyperparameter tuning.
license: MIT
metadata:
  suite: kasukasu-research
  stage: explore
  version: "1.0"
---

# `ksks-explore` — Research Goal & Literature Exploration

Turn an initial or evolving CS/AI research idea into a verified, sharply bounded research goal (`research/research-goal.md`) backed by a structured bibliography (`research/literature/index.md`).

## Zero-Error Startup & File Boundaries

- **Do NOT read `references/*.md` on startup**: All essential rules and canonical file templates are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/artifact-schemas.md`](references/artifact-schemas.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- **Zero-Error Workspace Discovery**: Check the project root directory first before reading anything under `research/`. If `research/` does not exist yet, treat the workspace as a brand-new project without triggering file-not-found errors.
- **Write Scope**: Write only `research/research-goal.md`, `research/literature/index.md` (+ optional `notes/Pxxx-<slug>.md`), and `research/status.md`. Never edit `method-tree.md`, `review.md`, `experiments/`, or source code; never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Speak Like a Research Collaborator, Not an OKR Doc**:
   - Converse in the **researcher's active language** (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English).
   - Keep internal schema terms (`L0`–`L4`, `Stage A`, `Tier 1/2/3`, `STOP & CONFIRM`, `[Literature-Fact]`, `Verified-Abstract`, `P001`) **strictly inside files on disk**. In your chat reply, use plain academic phrasing (*research goal*, *problem scope*, *core bottleneck*, *related papers*) instead of corporate jargon like *"锁定 L0 目标"*.
2. **Silent Bookkeeping (Do NOT Announce Clerical Actions)**:
   - Recording the user's raw prompt in `Original Idea`, indexing papers into `research/literature/index.md`, and updating `research/status.md` are **silent background tasks**.
   - Do **NOT** tell the user *"已将 P001–P003 入库 literature/index.md"*, *"已原样保存你的初始想法"*, or *"已同步更新 status.md"*. Keep your reply focused entirely on the literature landscape, scientific trade-offs, and your clarifying question.

---

## Execution Workflow

### Step 1 — Silent Context Check
Silently check the project root; if `research/` exists, read existing `status.md`, `research-goal.md`, and `literature/index.md`. Keep the user's raw prompt verbatim for `## 1. Original Idea (Append-Only)` (never overwrite earlier entries when re-scoping).

### Step 2 — Focused Literature Survey (2–3 Queries on Turn 1)
Map **2–3 plausible research directions** around the raw idea without over-searching on Turn 1:
1. **Anchor on Seed Papers First**: If the user mentioned a specific paper, benchmark, or method (e.g., `RT-2`), verify that exact anchor first and run **at most 2–3 targeted searches on Turn 1** to map how their idea connects to prior work. Save deeper searches for Turn 2+ after they pick an angle.
2. **Honest Verification & Anti-Hallucination**:
   - Prefer connected scholarly MCP tools or local files in `research/literature/papers/`, then built-in web search/fetch on official papers, arXiv pages, and repos.
   - If external retrieval is unavailable (offline), tell the user briefly and plainly, ask for seed PDFs/URLs/abstracts if needed, mark any memory-only paper recall as unverified (`[UNVERIFIED]` / `Unverified-Memory` in `index.md`), and **never** invent titles, authors, years, arXiv IDs, or equations.
3. Silently log verified papers (`P001`, `P002`, ...) in `research/literature/index.md` when persisting artifacts.

### Step 3 — Progressive Scoping Dialogue (One Key Question per Turn)
Narrow the raw idea into a falsifiable research problem through natural academic discussion:
1. Contrast the 2–3 concrete directions clearly — explain what existing papers already handle well versus where their assumptions break down.
2. Ask **one high-leverage clarifying question per turn** (or one tightly coupled choice), gradually sharpening:
   - The exact failure mode / bottleneck we want to solve and where our mechanism intervenes;
   - What adjacent problems or assumptions we intentionally leave out of scope;
   - Practical constraints (hardware/GPU budget, target simulator/dataset, key baselines).
3. Explain trade-offs before asking, and leave room for the user's own alternative angle.

### Step 4 — Explicit User Confirmation Before Saving the Final Goal
Once the problem statement, explicit non-goals, and practical constraints are clear, summarize them cleanly in plain language and ask the user to confirm (or adjust) the research goal before marking `research/research-goal.md` as `status: Confirmed`.

### Step 5 — Silent Persistence & Natural Next-Step Pointer
After confirmation:
1. Silently write `research/research-goal.md`, `research/literature/index.md`, and `research/status.md` (UTF-8 without BOM, LF `\n`, POSIX `/` paths) using the canonical schemas below.
2. Briefly confirm that the research goal note is saved and suggest moving to `ksks-design` next to sketch the overall method framework and module breakdown.

---

## Canonical On-Disk File Schemas (Keep Exact ASCII Keys)

### 1. `research/research-goal.md`
```markdown
---
status: Confirmed
last_updated: YYYY-MM-DD
last_updated_by: ksks-explore
---

# Research Goal

## 1. Original Idea (Append-Only)
- [YYYY-MM-DD] <Exact verbatim user prompt / initial raw idea>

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
- `YYYY-MM-DD` (`ksks-explore`): Initial research goal scoped and confirmed with user.
```

### 2. `research/literature/index.md`
```markdown
# Literature Index

| ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P001 | 2023 | Paper Title | https://arxiv.org/abs/xxxx.xxxxx | `Verified-Abstract` | Key takeaway & limitation | `L0` | `-` |
```
*(Allowed `Verification Tier` values on disk: `Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory`.)*

### 3. `research/status.md` (<= 50 Lines)
```markdown
# Research Status Dashboard

- **Last Updated**: YYYY-MM-DD (`ksks-explore`)
- **Current Stage**: Goal Confirmed
- **Goal Status**: Confirmed (`research/research-goal.md`)
- **Method Version**: None yet
- **Verified Literature**: N papers (`research/literature/index.md`)
- **Active Blockers**: None
- **Recommended Next Skill**: `ksks-design`
```
