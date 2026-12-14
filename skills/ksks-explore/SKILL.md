---
name: ksks-explore
description: Transform a vague CS/AI research idea into a literature-grounded research goal with explicit scope and non-goals in research/research-goal.md. Use when scoping a new research topic or revising L0 boundaries. Do not use for coding, debugging, or hyperparameter tuning.
license: MIT
metadata:
  suite: kasukasu-research
  stage: explore
  version: "1.0"
---

# `ksks-explore` — Stage A: Research Goal & Literature Exploration

Turn an initial or evolving CS/AI research idea into a verified, sharply bounded `L0` research goal (`research/research-goal.md`) backed by a structured bibliography (`research/literature/index.md`).

## Zero-Error Startup & Optional References

- **Do NOT read `references/*.md` on startup**: All essential rules and canonical templates for `research-goal.md`, `literature/index.md`, and `status.md` are inlined below so Turn 1 starts immediately with zero extra file reads.
- Optional deep references (open ONLY if you need secondary artifact details; if blocked by a sandbox or symlink protection rule, continue immediately using the inlined templates below without retrying):
  - [`references/research-protocol.md`](references/research-protocol.md)
  - [`references/artifact-schemas.md`](references/artifact-schemas.md)
- **Zero-Error Workspace Discovery**: List the project root directory first (avoid calling `read_file` or `ls` on `research/...` before checking whether `research/` exists). If `research/` does not exist yet, treat the workspace as a brand-new project with zero tool errors.

---

## Core Governance & Role-Based Access Control (RBAC)

- **Language Mirroring**: Converse and write analytical prose in the **researcher's active language** (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English). Keep YAML keys, numbered section headings, paper IDs (`P001`), layer tags (`L0`), verification tiers (`Verified-FullText`, `Verified-Abstract`, `Verified-Metadata`, `Unverified-Memory`), and `[UNVERIFIED]` markers in **canonical ASCII**. Write UTF-8 without BOM, LF (`\n`), POSIX `/` paths.
- **RBAC**:
  - **Reads** (only if `research/` exists): `research/status.md`, `research/research-goal.md`, `research/literature/index.md`, `research/literature/papers/*`.
  - **Writes**: `research/research-goal.md`, `research/literature/index.md` (+ `research/literature/notes/Pxxx-<slug>.md`), `research/status.md`.
  - **Forbidden**: Never create or edit `research/method-tree.md`, `research/review.md`, `research/experiment-plan.md`, `experiments/`, or source code. Never read `research/reviews/archive/*` unless explicitly asked.

---

## Execution Workflow

### Step 1 — Non-Failing Context Check & Verbatim Idea Capture
1. Inspect the workspace root; if `research/` exists, read existing `status.md`, `research-goal.md`, and `literature/index.md`.
2. Capture the user's raw research idea **verbatim** (timestamped, never paraphrased or overwritten) for `## 1. Original Idea (Append-Only)` in `research/research-goal.md`.
   - If re-scoping an existing `L0` goal, keep all earlier `Original Idea` entries intact and append the new trigger.

**Completion Criterion**: Workspace state checked without file-not-found errors and raw user idea preserved verbatim.

### Step 2 — Focused Three-Tier Literature Survey (2–3 Queries on Turn 1)
Map **2–3 plausible research directions** around the raw idea without over-searching on Turn 1:

1. **Anchor on Seed Papers First**: If the user mentioned any specific paper, benchmark, or method (e.g., *"my senior recommended RT-2"*), verify that exact anchor paper first, then run **at most 2–3 targeted searches on Turn 1** to map how the user's idea intersects prior work. Reserve deeper branch searches for Turn 2+ after the user picks an angle.
2. **Three-Tier Acquisition & Anti-Hallucination**:
   - *Tier 1*: Connected scholarly MCP tools (if available) or user files in `research/literature/papers/`.
   - *Tier 2*: Built-in web search/fetch on official papers, arXiv abstracts/HTML, proceedings, or official repos.
   - *Tier 3 (Offline Guardrail)*: If external retrieval is unavailable, explicitly notify the user, request seed PDFs/URLs/abstracts in `research/literature/papers/`, tag any parametric-memory lead `[UNVERIFIED]` + `Unverified-Memory`, and **never** fabricate paper titles, authors, years, arXiv IDs, or equations.
3. Track every paper (`P001`, `P002`, ...) with its honest `Verification Tier` (`Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory`).

**Completion Criterion**: Seed paper(s) and 2–3 concrete literature directions verified fast with zero fabricated citations.

### Step 3 — Progressive Scoping Dialogue (One Branching Question per Turn)
Narrow the raw idea into a falsifiable `L0` goal through concise dialogue:
1. Contrast the 2–3 literature routes clearly:
   - What prior work already solves (`[Literature-Fact]` citing `Pxxx` + tier).
   - Where prior assumptions fail or leave an open gap (`[Theoretical-Derivation]` or `[Research-Hypothesis]`).
2. Ask **one high-leverage scoping question per turn** (or one tightly coupled cluster), progressing across turns through:
   - **Target Bottleneck & Intervention Locus**: Where exactly does our idea intervene, and what concrete failure mode does it fix?
   - **Scope & Explicit Non-Goals**: Which settings, assumptions, or adjacent tasks are excluded?
   - **Hard Constraints**: Compute/GPU budget, accessible datasets/simulators, and must-compare baselines.
3. Always explain trade-offs first and invite the user to propose an alternative angle or request deeper literature lookup on one branch.

**Completion Criterion**: Problem statement, literature gap, non-goals, and practical constraints surfaced clearly.

### Step 4 — `STOP & CONFIRM` Gate on `L0` Research Goal
Present the consolidated `L0` summary (`Confirmed Research Goal (L0)`, `Scope & Explicit Non-Goals`, `Constraints`, `Open Questions`).

> **STOP & CONFIRM**: Ask the researcher to explicitly confirm locking this `L0` goal (or specify adjustments). Do NOT mark `status: Confirmed` in `research/research-goal.md` until the researcher approves.

**Completion Criterion**: Explicit user confirmation received for `Confirmed Research Goal (L0)`.

### Step 5 — Persist Artifacts & Route Next Stage
Write the three artifacts using the exact canonical schemas below, then recommend `ksks-design` to build the `L1`/`L2` methodology backbone.

---

## Inlined Canonical Artifact Templates

### 1. `research/research-goal.md` (6 Fixed Sections)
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
- `YYYY-MM-DD` (`ksks-explore`): Initial L0 goal scoped and confirmed with user.
```

### 2. `research/literature/index.md`
```markdown
# Literature Index

| ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P001 | 2023 | Paper Title | https://arxiv.org/abs/xxxx.xxxxx | `Verified-Abstract` | Key takeaway & limitation | `L0` | `-` |
```
*(Optional deep note for pivotal papers only: `research/literature/notes/P001-<short-slug>.md`.)*

### 3. `research/status.md` (<= 50 Lines)
```markdown
# Research Status Dashboard

- **Last Updated**: YYYY-MM-DD (`ksks-explore`)
- **Current Stage**: Stage A — Goal Confirmed
- **Goal Status**: Confirmed (`research/research-goal.md`)
- **Method Version**: None yet
- **Verified Literature**: N papers (`research/literature/index.md`)
- **Active Blockers**: None
- **Recommended Next Skill**: `ksks-design` (establish L1/L2 methodology backbone)
```
