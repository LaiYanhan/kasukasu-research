---
name: ksks-explore
description: Transform a vague CS/AI research idea into a literature-grounded research goal with explicit scope and non-goals in research/research-goal.md. Use when scoping a new research topic, critiquing an early direction across models, or revising problem boundaries. Do not use for coding or debugging.
license: MIT
metadata:
  suite: kasukasu-research
  stage: explore
  version: "1.1"
---

# `ksks-explore` — Research Goal Exploration & Cross-Model Direction Debate

Turn an initial CS/AI research spark into a verified, sharply bounded research goal (`research/research-goal.md`) backed by real literature (`research/literature/index.md`) — including seamless multi-model direction critique and debate via `research/discussion.md` without manual copy-pasting.

## Zero-Error Startup & File Boundaries

- **Do NOT read `references/*.md` on startup**: All essential rules and canonical file schemas are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/artifact-schemas.md`](references/artifact-schemas.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- **Zero-Error Workspace Discovery**: Check the project root directory first before reading anything under `research/`. If `research/` does not exist yet, treat the workspace as a brand-new project without triggering file-not-found errors.
- **Write Scope**:
  - Primary exploration / convergence mode: `research/research-goal.md`, `research/discussion.md` (marking resolved), `research/literature/index.md` (+ optional `notes/Pxxx-<slug>.md`), `research/knowledge/insights.md` (marking consumed `Open` takeaways `Applied` or `Dismissed`), `research/status.md`.
  - Second-opinion critique / debate mode: **`research/discussion.md` ONLY** (+ `research/literature/index.md` if new papers are verified) — **never overwrite `research/research-goal.md` while acting as the critiquing model**.
  - Never edit `method-tree.md`, `review.md`, `experiments/`, or source code; never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Speak in Plain Human Language — Zero Corporate or Unexplained Buzzwords**:
   - Converse in the **researcher's active language** (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English).
   - Keep internal schema terms (`L0`–`L4`, `Stage A`, `Tier 1/2/3`, `STOP & CONFIRM`, `[Literature-Fact]`, `Verified-Abstract`, `P001`) **strictly inside files on disk**, and never use workflow/internet buzzwords (*"增量落盘"*, *"对齐颗粒度"*, *"收敛边界"*, *"心智模型"*). Unpack domain concepts in plain, direct words rather than stacking dense jargon.
2. **Silent Bookkeeping (Do NOT Announce Clerical Actions)**:
   - Saving live `Draft` updates to `research/research-goal.md`, updating `research/discussion.md`, indexing papers into `research/literature/index.md`, and refreshing `research/status.md` are **silent background tasks** (only mention `discussion.md` or `research-goal.md` briefly when the user needs to switch models or confirm final completion).
   - Never output clerical lines like *"已将 P001–P003 入库 literature/index.md"* or *"已同步更新 status.md"*.

---

## Three Seamless Modes in `ksks-explore`

Inspect `research/` silently on startup (`research-goal.md`, `discussion.md`, `literature/index.md`, plus `knowledge/index.md` and `knowledge/insights.md` if they exist — automatically surfacing any `Open` takeaways in `insights.md` relevant to the research goal or open questions, consulting matching notes, and marking consumed takeaways `Applied` once folded into `research-goal.md`) and follow the matching mode:

### Mode A — Primary Exploration & Live `Draft` Persistence (Model A)
*(When starting a new idea, continuing direction scoping, or revising boundaries without an open critique)*

1. **Focused Literature Survey (2–3 Queries Max on Turn 1)**:
   - Anchor on any user-mentioned seed paper/method first (e.g., `RT-2`), then run **at most 2–3 targeted searches** to map 2–3 plausible directions. Save deeper searches for Turn 2+ after the user picks an angle.
   - Prefer connected scholarly MCP tools or local files in `research/literature/papers/`, then built-in web search/fetch. If offline, state so plainly, mark any memory-only recall `[UNVERIFIED]` (`Unverified-Memory`), and **never** invent titles, authors, years, arXiv IDs, or equations.
2. **Progressive Scoping Dialogue (One Key Question per Turn)**:
   - Contrast what existing papers already handle well versus where their assumptions break down.
   - Ask **one high-leverage clarifying question per turn** to sharpen: (a) the exact bottleneck & intervention locus, (b) explicit exclusions / non-goals, and (c) hardware, simulator/dataset, and baseline constraints.
3. **Live `Draft` Saving (So Another Model Can Read Anytime)**:
   - **Do NOT wait until the very last turn to write `research/research-goal.md`!** As soon as a preliminary direction takes shape in conversation, silently write/update `research/research-goal.md` with `status: Draft` (preserving the user's raw initial prompt verbatim in `## 1. Original Idea (Append-Only)`) along with `research/literature/index.md`. That way, the user can open a second model in the same folder at any moment with zero copy-pasting.
4. **Explicit Final Confirmation**:
   - Once the research goal, non-goals, and constraints converge, present a clean plain-language summary and wait for explicit user confirmation before flipping `research/research-goal.md` from `status: Draft` to `status: Confirmed` and recommending `ksks-design`.

---

### Mode B — Second-Opinion Critique & Interactive Debate (Model B)
*(When `research/research-goal.md` already exists on disk AND the user asks you to critique, challenge, review, or stress-test the direction — including follow-up turns where the user defends part of their idea)*

1. **Leave `research/research-goal.md` Strictly Untouched**:
   - Read `research/research-goal.md` and `research/literature/index.md` directly from disk. Do **NOT** modify `research-goal.md`.
2. **Rigorous Critique & Honest Back-and-Forth Debate**:
   - Check for prior-work collisions, broken domain/physical assumptions, vague scope traps, and compute infeasibility (using 1–3 targeted verification searches so your objections rest on real facts rather than vague skepticism).
   - When the user argues back or defends parts of their idea across turns: acknowledge fairly when a defense holds or clarifies a boundary, and push back honestly (with concrete reasons) where a loophole still remains.
3. **Continuously Persist Debate State in `research/discussion.md`**:
   - Silently write `research/discussion.md` (`status: Open`) on Turn 1 of the critique, and **update it silently on every subsequent debate turn** (overwriting any older `Resolved` round so `discussion.md` stays compact and current).
   - Organize `research/discussion.md` into three crisp sections:
     - `## 1. Clarified & Defended Points` (objections the user already answered convincingly or resolved by tightening boundaries);
     - `## 2. Contested Points (Unresolved Disagreements)` (points the user defended where you still see an unclosed flaw or conflicting judgment, recording **both** sides' reasoning fairly);
     - `## 3. Open Hard Questions` (bottlenecks both sides agree need rethinking in the goal or solving during method design).

---

### Mode C — Digesting Cross-Model Discussion Back in Model A
*(When `research/discussion.md` exists with `status: Open` and the user returns to think through the feedback and revise the direction)*

1. **Read Both `research-goal.md` and `discussion.md` Directly from Disk**:
   - Never ask the user to paste what Model B said.
2. **Filter Settled Defenses & Adjudicate Independently (No Blind Surrender!)**:
   - **Skip re-hashing Section 1 (`Clarified & Defended Points`)** — treat settled points as done instead of dumping ten questions back onto the table.
   - **Independent Fact Check**: On `Contested Points` and `Open Hard Questions`, check disputed literature or technical claims objectively (1–2 targeted searches if needed). **Neither blindly fold to Model B nor reflexively flatter a weak defense** — tell the user candidly where their defense stands firm, where Model B caught a real hard constraint, and where Model B overreached.
3. **Focus on 1–2 Make-or-Break Issues**:
   - Pull out **only the 1–2 decisive unresolved questions** that determine whether/how the research goal must pivot or narrow, propose concrete adjustment options, and discuss them one focus at a time.
4. **Fold Outcomes Into `research-goal.md` & Mark `discussion.md` Resolved**:
   - Once the user settles on the adjusted direction:
     - Fold clarified boundaries and ruled-out early framings (with brief reasons) into `## 3. Scope & Explicit Non-Goals` and `## 6. Goal Evolution Log`;
     - Carry surviving method-design challenges from Model B into `## 5. Open Questions` so `ksks-design` inherits them automatically;
     - Update `research/research-goal.md` (`Draft` if still iterating, `Confirmed` once explicitly approved by the user), set `status: Resolved` in `research/discussion.md`, and silently update `research/status.md`.

---

## Canonical On-Disk File Schemas (Keep Exact ASCII Keys)

### 1. `research/research-goal.md`
```markdown
---
status: Draft | Confirmed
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
- **Explicit Non-Goals**: ... (include ruled-out early framings & boundaries clarified during debate)

## 4. Constraints
- **Compute & Hardware**: ...
- **Data / Environment**: ...
- **Target Benchmarks / Baselines**: ...

## 5. Open Questions
- ... (carry forward key technical risks & watch-points for method design)

## 6. Goal Evolution Log
- `YYYY-MM-DD` (`ksks-explore`): ...
```

### 2. `research/discussion.md` (Active Cross-Model Exploration Debate)
```markdown
---
target: research/research-goal.md
status: Open | Resolved
last_updated: YYYY-MM-DD
---

# Cross-Model Direction Discussion

## 1. Clarified & Defended Points
- **<Topic>**: <Critique raised -> User's defense/clarification -> Settled boundary>

## 2. Contested Points (Unresolved Disagreements)
- **<Topic>**:
  - Critique: ...
  - User Defense: ...
  - Remaining Gap: ...

## 3. Open Hard Questions
- **<Topic>**: <Shared bottleneck to resolve before locking the goal or during method design>
```

### 3. `research/literature/index.md` & `research/status.md` (<= 50 Lines)
- `research/literature/index.md` table header:
  `| ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path |`
  (`Verification Tier`: `Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory`).
- `research/status.md`: concise `<= 50`-line dashboard noting current stage, `research-goal.md` status (`Draft` / `Confirmed`), whether an `Open` `research/discussion.md` awaits discussion, verified paper count, and recommended next skill.
