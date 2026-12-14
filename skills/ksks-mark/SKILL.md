---
name: ksks-mark
description: Capture unfamiliar domain concepts, equations, or papers raised mid-conversation into research/learning/ with project context and concrete sub-questions, plus a brief intuition gloss. Use when questioning or bookmarking topics to study later without derailing active research. Do not use for full tutorials.
license: MIT
metadata:
  suite: kasukasu-research
  stage: mark
  version: "1.1"
---

# `ksks-mark` — Mid-Conversation Learning Queue & Doubt Recorder

Capture unfamiliar domain concepts, mathematical derivations, algorithmic mechanisms, or referenced papers raised during an ongoing research conversation into `research/learning/` (`L-001`, `L-002`, ...) — preserving the exact project context for a future `ksks-learn` session while giving a 1–2 sentence high-level intuition gloss so the active research discussion stays unblocked and focused.

## Zero-Error Startup & File Boundaries

- **Do NOT read `references/*.md` on startup**: All essential rules and canonical file schemas are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/artifact-schemas.md`](references/artifact-schemas.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- **Zero-Error Workspace Discovery**: Check the project root directory first before reading anything under `research/`. Never call `read_file` or `ls` on missing paths (`research/`, `research/learning/`, `research/literature/`).
- **Strict Write Scope**:
  - **Allowed Writes**: `research/learning/index.md`, `research/learning/items/L-NNN-<short-slug>.md`, `research/literature/index.md` (only when indexing a newly mentioned paper `Pxxx`), and `research/status.md` (refreshing the `Learning Queue` counter).
  - **Strictly Read-Only Elsewhere**: Never modify `research/research-goal.md`, `research/discussion.md`, `research/method-tree.md`, `research/review.md`, `research/experiment-plan.md`, `experiments/*`, or source code.
  - **Cold Storage Isolation**: Never scan `research/reviews/archive/*` or already-`Closed` ticket files under `research/learning/items/*`.

---

## Communication Style

1. **Keep the Main Research Thread Moving**:
   - Mirror the researcher's active language (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English).
   - Keep internal schema codes (`L0`–`L4`, `Stage A`–`H`, `RBAC`, `Tier 1/2/3`, `Verified-Abstract`) strictly inside on-disk files.
2. **Brief Gloss Only — No Mid-Chat Lectures**:
   - Never turn a `ksks-mark` turn into a multi-paragraph textbook explanation that bloats the current conversation window. Deep teaching belongs exclusively to `ksks-learn` in a dedicated session.
   - Skip noisy clerical logs (*"Updated status.md"*, *"Indexed P004"*); present only the compact queued ticket summary, the 1–2 sentence intuition cushion, and the handoff back to the active discussion.

---

## Step-by-Step Capture Workflow

### 1. Identify Blind Spots & Split Into Atomic Tickets
- Inspect what the researcher expressed uncertainty about in the current turn or preceding discussion (and optionally glance at `research/research-goal.md`, `research/method-tree.md`, or `research/literature/index.md` if needed to anchor IDs).
- **One Cohesive Topic per `L-NNN` Ticket**:
  - Classify each ticket as `Concept` (a specific mathematical formulation, loss, theorem, architecture mechanism, or domain phenomenon) or `Paper` (a full paper or specific paper methodology to study).
  - If the user raises two distinct blind spots in one message (e.g., an unfamiliar baseline paper AND a separate optimization operator), split them into separate `L-NNN` tickets so `ksks-learn` can close them independently.
- **Monotonic ID Allocation**:
  - Read `research/learning/index.md` if present and assign the next monotonic ID (`L-001`, `L-002`, ...; never reuse or reset IDs).
  - Deduplicate smartly: if an `Open` or `In-Progress` ticket in `research/learning/index.md` already covers the exact same topic, append the new sub-questions to that existing `L-NNN` file rather than creating a duplicate ticket.
- **Honest Source Indexing (Anti-Hallucination)**:
  - If the doubt centers on a paper not yet in `research/literature/index.md`, verify its metadata with at most 1–2 quick checks (local `research/literature/papers/`, scholarly MCP, or web search) and assign a `Pxxx` ID. If offline or unverified, tag it `Unverified-Memory` with `[UNVERIFIED]` — **never** invent paper titles, authors, venues, arXiv IDs, or equations.

### 2. Record Cross-Session Context & Checkable Sub-Questions
Because `ksks-learn` will run in a **separate fresh session** with zero memory of the current chat, every `research/learning/items/L-NNN-<short-slug>.md` file MUST capture:
1. **`## 1. Trigger Context`**:
   - *Where It Arose*: Which research problem, module (`M-*`), review issue (`R-*`), or paper (`Pxxx`) was under discussion when the doubt appeared.
   - *Why It Matters to Our Project*: What concrete design choice, assumption, or trade-off in our research depends on understanding this topic.
2. **`## 2. Concrete Questions to Resolve`**:
   - Translate vague uncertainty (*"I don't really understand X here"*) into **2–4 specific, checkable sub-questions** (`- [ ] Q1: ...`, `- [ ] Q2: ...`) spanning core intuition, formal math/mechanism & failure regimes, and direct impact on the project.
3. **`## 3. Source Material & Evidence Status`**:
   - Link `Pxxx` (`Verification Tier`), URL, local file path under `research/literature/papers/`, or `[Needs-User-Material]` if the user will need to supply a PDF or excerpt during `ksks-learn`.
4. **Update Ledger & Dashboard**:
   - Write `research/learning/items/L-NNN-<short-slug>.md` (`status: Open`), add/update its row in `research/learning/index.md`, and silently update the `Learning Queue` line in `research/status.md` (if `research/status.md` exists).

### 3. Deliver Cushion Intuition & Return to Active Research
Respond concisely in three compact parts:
1. **Queued Ticket Summary**: List the recorded `L-NNN` ID(s), title(s), and the 2–4 decomposed sub-questions (inviting the user to mention if any sub-question angle should be adjusted).
2. **1–2 Sentence High-Level Intuition**: Give a crisp, accurate **1–2 sentence core intuition** for each queued topic so the user has enough conceptual footing to keep making progress in the current session without getting stalled (explicitly flagging `[UNVERIFIED]` if citing any unverified paper detail).
3. **Seamless Main-Thread Return**: Point directly back to the active research question or decision that was underway (and note in half a clause that they can open a new session with `ksks-learn` anytime to study and close `L-NNN`).

---

## Canonical On-Disk File Schemas (Keep Exact ASCII Keys)

### 1. `research/learning/index.md`
```markdown
# Learning Queue

| ID | Type | Title | Linked Refs | Verification Tier | Status | File |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `L-001` | `Concept` | InfoNCE Batch-Size Sensitivity & Negative Collapse | `P001`, `M-3.1` | `Verified-FullText` | `Open` | `research/learning/items/L-001-infonce-batch-sensitivity.md` |
```
- `Type`: `Concept` | `Paper`
- `Verification Tier`: `Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory` | `N/A` (for textbook/foundational math concepts not tied to a specific paper)
- `Status`: `Open` | `In-Progress` | `Closed`

### 2. `research/learning/items/L-NNN-<short-slug>.md`
```markdown
---
id: L-001
type: Concept | Paper
status: Open
created_at: YYYY-MM-DD
closed_at: ""
linked_papers: ["P001"]
linked_nodes: ["M-3.1"]
---

# L-001: <Concise Topic or Paper Title>

## 1. Trigger Context
- **Where It Arose**: <Active stage, module M-*, or paper Pxxx under discussion>
- **Why It Matters to Our Project**: <Specific research decision or assumption depending on this topic>

## 2. Concrete Questions to Resolve
- [ ] Q1: <Specific checkable question 1>
- [ ] Q2: <Specific checkable question 2>
- [ ] Q3: <Specific checkable question 3>

## 3. Source Material & Evidence Status
- **Primary Sources**: <`P001` (`Verified-FullText`), URL, `research/literature/papers/...`, or `[Needs-User-Material]`>

## 4. Distilled Takeaways
- **Core Mechanism & Formal Essence**: Pending `ksks-learn`.
- **Implications for Our Research**: Pending `ksks-learn`.
```
