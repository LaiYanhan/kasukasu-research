---
name: ksks-revise
description: Discuss open issues in research/review.md with the user, revise research/method-tree.md with minimal disruption, and record discarded ideas so future sessions avoid repeating dead-ends. Use after ksks-review. Do not use for ad-hoc code fixes.
license: MIT
metadata:
  suite: kasukasu-research
  stage: revise
  version: "1.0"
---

# `ksks-revise` — Review Triage & Method Revision

Walk through unresolved critiques in `research/review.md` with the researcher, evaluate which points are genuinely valid, apply user-confirmed updates to `research/method-tree.md` with minimal unnecessary churn, and record discarded approaches so future sessions never repeat them.

## Zero-Error Startup, Scripts & File Boundaries

- **Do NOT read `references/*.md` on startup**: All triage, negative-knowledge recording, and schema rules are inlined below. (Optional deep references [`references/research-protocol.md`](references/research-protocol.md) and [`references/method-tree-schema.md`](references/method-tree-schema.md) are for edge-case lookups only; skip immediately without retrying if blocked by a sandbox or symlink boundary.)
- Bundled linter (run silently in Step 5 after updating `research/method-tree.md`): [`scripts/ksks_tree_lint.py`](scripts/ksks_tree_lint.py).
- **Zero-Error Workspace Discovery**: Check project root and `research/` first before calling `read_file`.
- **Write Scope**: After explicit user confirmation, update `research/method-tree.md` (including its bottom `Graveyard` table), `research/review.md` (`Status` and `Resolution Note` fields only — never rewrite the reviewer's original critique), `research/literature/index.md` (if new papers were verified), `research/knowledge/insights.md` (marking consumed `Open` takeaways `Applied`), and `research/status.md`. Never edit `experiments/` or source code; never read `research/reviews/archive/*` unless asked.

---

## Communication Style (Read Carefully!)

1. **Natural Academic Discussion — Keep Schema Labels Internal**:
   - Converse in the **researcher's active language**.
   - Keep `L0`–`L4`, `Proven-Error`, `Graveyard`, `D-001`, `[Superseded]`, and `STOP & CONFIRM` **strictly inside files on disk**. In conversation, say *core framework flaw*, *local loss/hyperparameter adjustment*, *backup candidate*, and *recording why we ruled out that approach* — never corporate jargon like *"按 L4 -> L0 最小冲击升级分诊"* or *"蒸馏进黑历史墓园"*.
2. **Silent Bookkeeping**:
   - Do **NOT** announce *"已将弃用方案写入 Graveyard D-002"*, *"已更新 review.md 状态与 status.md"*, or *"ksks_tree_lint.py 检查通过"*. Handle all file formatting, linting, and status updates silently.

---

## Execution Workflow

### Step 1 — Silent Check & Prioritizing Premise-Breaking Flaws
1. Check workspace root -> `research/`:
   - If `research/review.md` does not exist yet, answer any immediate methodological question directly and suggest `ksks-refine` (to edit modules directly) or `ksks-review` (to run an audit first) in one sentence.
2. Silently read `research/review.md` and `research/method-tree.md` (plus `research/knowledge/index.md` and `research/knowledge/insights.md` if present, opening relevant `K-NNN`/`Pxxx` study notes and factoring in any `Open` takeaways); gather all items with `- **Status**: Open`.
3. **Tackle Fundamental Flaws First**: If any open critique challenges the core problem premise or breaks the overall method framework (`Blocker`), bring that up first so the researcher never wastes time tweaking minor details on a broken foundation. (If the research goal itself needs rethinking, ask plainly whether to revisit `research-goal.md` via `ksks-explore`.)

### Step 2 — Independent Sanity Check on Reviewer Claims
Reviewers can be wrong or overly conservative. For each critique (or tightly related pair) you discuss:
1. Evaluate independently whether the mathematical or empirical concern actually holds (run 1–3 focused paper lookups only if needed; never rely solely on unverified memory).
2. Tell the user plainly whether you think the critique is valid, partially valid, better settled by an experiment, or safe to reject — and why.

### Step 3 — Prefer Local Fixes Before Overhauling the Framework
Once fundamental validity is secure, work through remaining open items one focused decision per turn:
1. Prefer a clean local adjustment (hyperparameter, normalization, loss term, or module detail) whenever it genuinely solves the problem; restructure module boundaries or the overall framework only when local fixes cannot work.
2. Check backup `[Candidate]` options already listed in `method-tree.md` (and check previously ruled-out ideas at the bottom of `method-tree.md`) before inventing new complexity.
3. Present 2–3 clear choices (including rejecting an invalid critique or deferring a close call to an empirical test with a concrete threshold) and wait for the researcher's confirmation before editing files.

### Step 4 — Silent Persistence & Recording Ruled-Out Ideas
When saving confirmed updates on disk:
1. Move any replaced `[Selected]` option to `[Superseded]` (or discarded option to `[Rejected]`) under `#### Candidates` with its exact failure/rejection condition.
2. Whenever a broader framework or cross-module mechanism is overturned, silently add a row to `## Dead-Ends & Rejected Decisions (Graveyard)` at the bottom of `research/method-tree.md`:
   `| D-002 | <Rejected Mechanism> | <Exact Failure / Rejection Condition> | <Re-open Trigger> | \`review-001\` / \`R-002\` |`
3. Check connected `M-*` modules in `#### Cross-Dependencies` for interface consistency (keeping `M-*` IDs fixed permanently).
4. In `research/review.md`, update `- **Status**:` (`Accepted` | `Partially-Accepted` | `Rejected` | `Deferred-To-Exp`) and `- **Resolution Note**:` on each resolved item.
5. Increment `method_version` (`last_updated_by: ksks-revise`) in `research/method-tree.md`.

### Step 5 — Silent Lint & Natural Next-Step Suggestion
1. Silently run `ksks_tree_lint.py` (`python3` on Linux/macOS, `python` on Windows; or manual 8-point schema check if sandboxed), fix any schema issues, and update `research/status.md` (<= 50 lines).
2. If the core framework changed substantially, suggest running another `ksks-review` pass; otherwise suggest `ksks-exp-init` (if starting experiments for the first time) or `ksks-exp-revise` (if iterating on existing runs).
