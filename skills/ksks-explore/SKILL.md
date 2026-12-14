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

## Bundled References

Read on demand when executing this workflow:
- [`references/research-protocol.md`](references/research-protocol.md) — Universal 11 invariants, 3-tier literature acquisition, verification tiers, and language mirroring rules.
- [`references/artifact-schemas.md`](references/artifact-schemas.md) — Exact Markdown schemas for `research/research-goal.md`, `research/literature/index.md`, and `research/status.md`.

---

## Language Mirroring & File Hygiene

- Converse with the researcher and write analytical prose in the **researcher's active language** (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English).
- Keep all YAML frontmatter keys, numbered section headings, paper IDs (`P001`), layer tags (`L0`), verification tier tokens (`Verified-FullText`, `Verified-Abstract`, `Verified-Metadata`, `Unverified-Memory`), and `[UNVERIFIED]` markers in **canonical ASCII**.
- Write all artifacts in **UTF-8 without BOM**, **LF (`\n`)** line endings, and **POSIX (`/`)** relative paths.

---

## Role-Based Access Control (RBAC)

- **Reads**: User prompt/ideas, `research/status.md` (if present), `research/research-goal.md` (if present), `research/literature/index.md` and `research/literature/papers/` (if present).
- **Writes** (only as specified below):
  - `research/research-goal.md`
  - `research/literature/index.md` and `research/literature/notes/Pxxx-<slug>.md`
  - `research/status.md`
- **Forbidden**:
  - Do NOT create or modify `research/method-tree.md`, `research/review.md`, `research/experiment-plan.md`, `experiments/`, or implementation source code.
  - Do NOT read `research/reviews/archive/` unless the user explicitly asks to inspect historical reviews.

---

## Execution Workflow

### Step 1 — Load Context & Preserve Verbatim Original Idea
1. Inspect `research/status.md`, `research/research-goal.md`, and `research/literature/index.md` if they already exist.
2. Record the user's raw research idea **verbatim** (timestamped, never paraphrased or overwritten) under `## 1. Original Idea (Append-Only)` in your working draft of `research/research-goal.md`.
   - If re-entering `ksks-explore` to re-scope an existing `L0` goal, keep all earlier `Original Idea` entries intact and append the new re-scoping trigger.
   - Initialize `research/research-goal.md` with `status: Draft` until Step 4 confirmation completes.

**Completion Criterion**: Existing workspace state checked and verbatim raw idea captured without loss.

### Step 2 — Three-Tier Breadth Literature Survey
Survey **2–3 plausible research directions** around the raw idea using the strict 3-tier acquisition hierarchy (`references/research-protocol.md`):

1. **Tier 1 (Scholarly MCP / Local Files)**: Query connected academic/literature MCP tools (if available in session) and inspect any PDFs or extracted notes placed in `research/literature/papers/`.
2. **Tier 2 (Web Search & Fetch)**: If networked search/fetch tools are available, verify real papers, official proceedings, arXiv abstracts/HTML, and official benchmark repos.
3. **Tier 3 (Offline Guardrail)**: If external retrieval is unavailable or blocked:
   - Explicitly declare to the user that the current session has no external network/literature access.
   - Ask the user to drop seed PDFs/abstracts into `research/literature/papers/`, share paper titles/URLs, or run retrieval in a networked session.
   - Any parametric-memory lead you mention MUST be tagged `[UNVERIFIED]` and `Unverified-Memory`, and you MUST NEVER invent titles, authors, venues, years, arXiv IDs, or equations.

For every surveyed paper:
- Assign a sequential `P001`, `P002`, ... ID in `research/literature/index.md` with its exact `Verification Tier` (`Verified-FullText`, `Verified-Abstract`, `Verified-Metadata`, or `Unverified-Memory`).
- Write a concise `research/literature/notes/Pxxx-<slug>.md` note only for pivotal papers that anchor the `L0` gap.

**Completion Criterion**: 2–3 literature directions mapped with honest verification tiers and zero fabricated citations.

### Step 3 — Progressive Scoping Dialogue (One Branching Decision per Turn)
Narrow the vague idea into a falsifiable `L0` research goal through focused dialogue:

1. Summarize the 2–3 literature routes, explicitly contrasting:
   - What prior work already solves (`[Literature-Fact]` citing `Pxxx` + tier).
   - Where prior assumptions break down (`[Theoretical-Derivation]` or `[Research-Hypothesis]`).
2. Ask **one high-leverage scoping question per turn** (or one tightly coupled cluster), covering in sequence across turns:
   - **Target Bottleneck & Novelty Angle**: Which exact failure regime or gap are we targeting?
   - **Scope & Explicit Non-Goals**: What problem settings, assumptions, or adjacent tasks are intentionally excluded?
   - **Hard Constraints**: Compute/GPU budget, accessible datasets/simulators, and must-beat baselines.
3. Always explain trade-offs before asking, and invite the user to propose a custom direction or request deeper literature verification on a specific branch.

**Completion Criterion**: Problem statement, literature gap, explicit non-goals, and practical constraints are all surfaced clearly.

### Step 4 — `STOP & CONFIRM` Gate on `L0` Research Goal
Present the consolidated draft of `research/research-goal.md`:
- `Confirmed Research Goal (L0)` (Problem Statement, Target Gap, Core Research Question, Success Definition)
- `Scope & Explicit Non-Goals`
- `Constraints` & `Open Questions`

> **STOP & CONFIRM**: Ask the researcher to explicitly confirm locking this `L0` goal (or specify adjustments) before marking `status: Confirmed` and transitioning to methodology design. Do NOT write `status: Confirmed` until the researcher approves.

**Completion Criterion**: Explicit user approval received for `Confirmed Research Goal (L0)`.

### Step 5 — Persist Artifacts & Route Next Stage
Once confirmed by the user:
1. Write `research/research-goal.md` following the 6-section schema in `references/artifact-schemas.md` (`status: Confirmed`, append entry to `## 6. Goal Evolution Log`).
2. Ensure `research/literature/index.md` is saved and synchronized with all cited `Pxxx` entries.
3. Write or update `research/status.md` (<= 50 lines) summarizing `Current Stage: Stage A — Goal Confirmed`, verified paper count, open questions, and next action.
4. Recommend invoking `ksks-design` next to establish the `L1`/`L2` methodology backbone in `research/method-tree.md`.
