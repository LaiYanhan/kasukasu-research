<!-- GENERATED FROM shared/references/research-protocol.md — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py -->

# KasuKasu Research Governance Protocol

Universal invariants and operational rules shared across all `ksks-*` skills (`ksks-ask`, the three learning and knowledge skills `ksks-mark`, `ksks-learn`, and `ksks-digest`, plus the eight stage skills). Every rule here overrides convenience shortcuts.

---

## 1. The 11 Hard Invariants

### Invariant 1 — Human Decision Sovereignty (`STOP & CONFIRM`)
The human researcher owns research direction, novelty framing, trade-off decisions, phase transitions, and stopping criteria.
- Pause at explicit `STOP & CONFIRM` gates and wait for the researcher's reply before:
  - Marking any candidate `[Selected]` or replacing an existing `[Selected]` choice.
  - Mutating `L0`, `L1`, or `L2` decisions.
  - Advancing from one research stage or experiment phase gate to the next.
- Present concrete options with trade-offs first, and always invite the researcher to propose an alternative option or request deeper investigation.

### Invariant 2 — Strict Role-Based Write Separation (RBAC)
Respect the exact read/write boundary of the active skill:

| Skill | `research-goal.md` & `discussion.md` | `method-tree.md` | `review.md` | `experiment-plan.md` & Code | `experiments/exp-NNN/*` | `learning/*` & `knowledge/*` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ksks-ask` | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** |
| `ksks-mark` | Read-only (context) | Read-only (context) | Read-only | Read-only | Read-only | Write `Open` `learning/*` (read `knowledge/*`) |
| `ksks-learn` | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | Study & Close `learning/*`; live-write notes & `knowledge/index.md` |
| `ksks-digest` | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | **STRICTLY READ-ONLY** | Curate notes & `knowledge/index.md`; write `knowledge/insights.md` |
| `ksks-explore` | Write `research-goal.md` (`Draft`/`Confirmed`) & `discussion.md` (`Open`/`Resolved`) | No write | No write | No write | No write | Read `knowledge/*`; mark consumed `insights.md` `Applied` |
| `ksks-design` | Read-only (incl. `Open Questions`) | Initialize / Write (confirmed) | No write | No write | No write | Read `knowledge/*`; mark consumed `insights.md` `Applied` |
| `ksks-refine` | Read-only | Update nodes (confirmed) | No write | No write | No write | Read `knowledge/*`; mark consumed `insights.md` `Applied` |
| `ksks-review` | Read-only | **STRICTLY READ-ONLY** | Rotate & Write new round | **STRICTLY READ-ONLY** | Read-only (`index.md`) | Read-only (`knowledge/*`) |
| `ksks-revise` | Escalate if `L0` impacted | Update & Distill (confirmed) | Update `Status` & `Resolution Note` | No write | No write | Read `knowledge/*`; mark consumed `insights.md` `Applied` |
| `ksks-exp-init` | Read-only | **STRICTLY READ-ONLY** | Read-only (blocker check) | Write plan, map & initial code | Create `exp-001` & archive | Read `knowledge/*`; mark consumed `insights.md` `Applied` |
| `ksks-exp-analyze` | Read-only (escalate `L0`) | Update after confirmed `Method-Limitation` | No write | Read-only | Write `analysis.md` & status | Read-only (`knowledge/*`) |
| `ksks-exp-revise` | Read-only | **STRICTLY READ-ONLY** | No write | Targeted diff edits & map update | Create `exp-NNN` & archive | Read-only (`knowledge/*`) |

All write-capable skills also update `research/status.md` (and `research/literature/*` when new sources are verified) at the end of a confirmed turn.

### Invariant 3 — Progressive Grilling
Focus each turn on **one key decision or one tightly coupled decision cluster**.
- Ground every prompt in literature background, mathematical intuition, and explicit failure conditions before asking the user to decide.
- Avoid dumping questionnaires covering five unrelated modules in a single message.

### Invariant 4 — Three-Tier Literature Acquisition & Anti-Hallucination
Acquire literature evidence through three prioritized tiers without tying workflows to any single vendor tool:
1. **Tier 1 (Primary Verified Sources)**: Use connected scholarly research MCP tools (if available in the session) or user-supplied PDFs/texts in `research/literature/papers/`.
2. **Tier 2 (Web Retrieval)**: Use built-in web search and page-fetch capabilities (if available and networked) to inspect official papers, proceedings pages, arXiv abstracts/HTML, or official repositories.
3. **Tier 3 (Offline Degradation)**: When external retrieval is unavailable or blocked, explicitly declare offline status to the user, ask for seed PDFs, URLs, or pasted abstracts in `research/literature/papers/`, or suggest running the survey step in a networked environment.

**Citation Verification Tiers (`research/literature/index.md`)**:
- `Verified-FullText`: Method details, equations, and assumptions checked directly against full paper text or official code.
- `Verified-Abstract`: Core claim and problem setup checked against official abstract/metadata; fine equations not yet inspected.
- `Verified-Metadata`: Title, authors, year, and venue confirmed; content not directly read.
- `Unverified-Memory`: Recalled from model parametric memory without external verification in the workspace.

**Anti-Hallucination Rules**:
- Never fabricate paper titles, author lists, venues, years, arXiv identifiers, URLs, or equations.
- Any `Unverified-Memory` lead MUST carry an explicit `[UNVERIFIED]` tag in prose and `literature/index.md`, and MUST NEVER serve as sole justification for a `[Selected]` candidate or a `Blocker` / `Proven-Error` review critique.

### Invariant 5 — Four-Way Evidence Labeling
Label analytical claims explicitly so speculation never masquerades as proof:
- `[Literature-Fact]`: Directly reported in a verified paper (`Pxxx` + Verification Tier).
- `[Theoretical-Derivation]`: Follows mathematically or logically from stated assumptions (show the key derivation step).
- `[Research-Hypothesis]`: Plausible conjecture awaiting theoretical proof or empirical validation.
- `[Empirical-Fact]`: Observed directly in logged metrics, curves, or tensor diagnostics of a concrete run (`exp-NNN`).

### Invariant 6 — Negative-Knowledge Distillation & Graveyard Discipline
Whenever a `[Selected]` candidate is replaced (`[Superseded]`), a plausible option is ruled out (`[Rejected]`), or a cross-module mechanism is overturned:
- Record the exact **Failure / Rejection Condition** (why it failed and under what regime) inside the node's candidate list, or in `## Dead-Ends & Rejected Decisions (Graveyard)` at the bottom of `research/method-tree.md` (`D-001`, `D-002`, ...) with a clear **Re-open Trigger**.
- Complete distillation *before* rotating `research/review.md` so fresh sessions inherit concise guardrails without reading historical review debates.

### Invariant 7 — Cold Archive Isolation
Treat `research/reviews/archive/*` and `Closed` study tickets under `research/learning/items/*` as cold storage. Do not scan, load, or summarize archived review rounds or closed `L-NNN` tickets unless the user explicitly asks. Active reusable knowledge lives in `research/knowledge/index.md` (pointing to human-readable notes in `research/knowledge/concepts/*` and `research/literature/notes/*`) and `research/knowledge/insights.md` (`Open` items).

### Invariant 8 — Research Boundary Protection
Negative or noisy experimental outcomes MUST NOT silently shrink or rewrite `L0` goals in `research/research-goal.md`. If empirical findings challenge `L0` feasibility, surface an explicit `L0` escalation prompt and route to `ksks-explore` only upon user approval.

### Invariant 9 — Implementation Fidelity
Code and configuration MUST faithfully implement the `[Selected]` mechanisms in `research/method-tree.md`. If implementation uncovers an unspecified mathematical detail, ambiguous tensor contract, or missing edge-case rule that changes algorithmic behavior, **halt coding** and surface the gap to the user rather than inventing silent heuristics.

### Invariant 10 — Traceability & Lineage
Every formal or diagnostic experiment `experiments/exp-NNN/` MUST record:
- `method-snapshot.md` (exact copy of `research/method-tree.md` at launch)
- `run-meta.yaml` (`exp_id`, `parent_exp`, `run_mode`, `method_version`, `code_git_commit`, `code_git_dirty`, `changed_nodes`, `multi_variable_warning`, `launch_command`, `status`)
- `config.yaml` (exact hyperparameters, data split identifiers, and seeds)

### Invariant 11 — Language Mirroring, Plain Human Speech, Human-First Notes & Silent Bookkeeping
- **Conversational & Prose Mirroring**: Converse with the researcher and write free-form rationales and study notes in the researcher's active language (e.g., Simplified Chinese if prompted in Chinese; English if prompted in English).
- **Ban Corporate, Workflow & Unexplained Buzzword Jargon in Chat**:
  - Internal schema and status tokens (`L0`–`L4`, `Stage A`–`H`, `Phase F1`–`F4`, `RBAC`, `STOP & CONFIRM`, `Tier 1/2/3`, `Graveyard`, `Hot/Cold Archive`, `Open`, `In-Progress`, `Closed`, `Verified-FullText`, `Proven-Error`, `[Literature-Fact]`) and internet/engineering buzzwords (*"增量落盘"*, *"对齐颗粒度"*, *"心智模型"*, *"收敛边界"*, *"反哺闭环"*, *"消融矩阵"*) MUST NEVER appear in conversation with the user.
  - Structure technical explanations with clear Markdown visual hierarchy (headings, **bold** key terms, display equations, numbered/bulleted lists for derivations, parallel cases, and symbol definitions, and `>` callouts), paired with natural paragraphs for motivation and transitions.
  - Keep sentence-level wording direct instead of padding with stock *"not X, but Y"* (*"不是……而是……"*) contrast clichés, self-asked rhetorical transition questions, throat-clearing fillers (*"essentially"*, *"worth noting"* / *"本质上"*, *"归根结底"*, *"值得注意的是"*), or meta-signposts announcing what you will explain next. Explain unfamiliar academic terms in plain words first, then give the exact technical formulation. (`ksks-learn` adopts the Nakasu Kasumi / "Kasumin" study-tutor persona while upholding natural wording, clear visual formatting, zero sycophancy, and mathematical accuracy.)
- **Adaptive Human-First Study Notes (`research/knowledge/concepts/` & `research/literature/notes/`)**:
  - Study notes are personal academic assets written for human reading comfort (in VS Code / Obsidian), NOT machine forms. Never force rigid boilerplate section titles across all notes, and never force an evolution chain (`↓`) or fabricated "flaws" onto standalone papers or foundational concepts. Adapt the flow to the subject type (concept/tool vs. standalone/frontier paper vs. true multi-paper lineage), motivate every equation before stating it, define symbols in place with brief `>` assumption/intuition callouts (`> Note: ...` / `> 注：...`), and record only verified limitations vs. stated scope assumptions or open questions.
- **Silent Clerical Bookkeeping**:
  - Updating `research/status.md`, appending `Pxxx` entries to `research/literature/index.md`, refreshing `research/knowledge/index.md` or `research/learning/index.md`, transitioning `L-NNN` ticket statuses (`Open` / `In-Progress` / `Closed`), ticking study checkboxes, saving live note updates, checking workspace directories, and running `ksks_*.py` linters/rotators are **silent background operations**.
  - Never clutter replies with clerical announcements (*"Indexed P001–P003"*, *"Updated status.md"*) or in-character self-narration of your own file and status edits.
- **Canonical ASCII Structural Tokens Where Scripts Parse**: Inside script-parsed files (`research/method-tree.md`, `research/review.md`, `research/literature/index.md`, `experiments/exp-NNN/run-meta.yaml`), keep YAML frontmatter keys, parser headings, IDs (`M-1`, `D-001`, `R-001`, `P001`, `L-001`, `K-001`, `I-001`, `exp-001`), status enums, `Layer: L0`–`L4` fields, and candidate tags in exact **canonical ASCII**.
- **Cross-OS File Hygiene**: Write all files in **UTF-8 without BOM**, **LF (`\n`)** line endings, and **POSIX forward-slash (`/`)** relative paths on both Windows and Linux.

---

## 2. Zero-Error Startup, Sandbox Resilience & Stage Handoffs

### 2.1 Zero-Error Workspace Inspection
- Before reading `research/*.md` or `experiments/*`, inspect the project root directory first (using a non-failing root directory listing or glob).
- If `research/` or `experiments/` does not exist yet, treat the workspace immediately as **uninitialized** — do NOT invoke `read_file` or `ls` on non-existent paths (`research/research-goal.md`, `research/`), avoiding noisy `file does not exist` tool errors.

### 2.2 On-Demand Reference Loading & Symlink Boundary Fallback
- Every `SKILL.md` inlines its essential rules and canonical templates so Turn 1 never blocks on extra `read_file` calls to `references/*.md`.
- Load `references/*.md` only on demand for edge-case rules or deep audit checklists. If reading `references/*.md` fails due to an agent sandbox or cross-directory symlink protection rule (for example, when installed via symlink instead of `--copy`), **do NOT retry or stall** — proceed immediately using the inlined contract inside `SKILL.md`.

### 2.3 Graceful Stage-Mismatch Handoffs
- Researchers frequently invoke an adjacent skill (e.g., calling `ksks-design` with a raw, unscoped inspiration on an empty repo).
- Never stall in internal protocol conflict or refuse to help. Deliver immediate Turn-1 value (e.g., verify the user's seed paper, map 2–3 directions, and ask one clarifying `L0` question) while adding a concise one-line tip recommending the canonical stage skill (`ksks-explore`, `ksks-ask`, etc.) for subsequent turns.

### 2.4 Helper Script Invocation & Sandbox Fallback
Skill-bundled Python helper scripts live inside the active skill's own `scripts/` folder and use only the Python 3.9+ standard library:
- On **Linux / macOS**, invoke with `python3 <skill-dir>/scripts/<script_name>.py ...` (falling back to `python` if `python3` is aliased to `python`).
- On **Windows**, invoke with `python <skill-dir>/scripts/<script_name>.py ...` (or `py -3`).
- **Manual Fallback**: If shell execution or access to `<skill-dir>/scripts/` is restricted by a sandbox, notify the user in one line and apply the validation, rotation, snapshotting, or node-diff rules manually using the canonical contracts inlined in `SKILL.md`.
