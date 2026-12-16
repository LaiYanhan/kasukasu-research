# KasuKasu Research (`kasukasu-research`) — Full Technical Specification

- **Version**: v1.3
- **Skill Prefix**: `ksks-*` (12 standalone skills: `ksks-ask` + 3 learning & knowledge skills + 8 stage skills)
- **Target Platforms**: OpenAI Codex (IDE Extension & CLI), OMP / Oh My Pi (CLI), Google Antigravity CLI (`agy`), and any `agentskills.io` / `npx skills` compatible agent (Claude Code, Cursor, etc.)
- **Target OS**: Windows & Linux (cross-platform synchronized research workflows)
- **Install Methods**: `npx skills@latest add <owner>/kasukasu-research -g --skill '*' --copy -y` (one-click CLI) and `python scripts/install.py` (zero-Node Python 3.9+ stdlib installer)
- **Standard Compliance**: Agent Skills open specification (`agentskills.io`) — self-contained skill folders (`SKILL.md`, `references/`, `scripts/`), Python 3.9+ standard library only.

---

## 1. Architecture Overview & Core Paradigm

### 1.1 Collaborative Research Paradigm
- **Researcher (Human)** owns research direction, novelty framing, cross-model disagreement adjudication, technical trade-offs, stage transitions, and stop criteria.
- **Agent** performs verified literature exploration, multi-model stress-testing, candidate discovery, theoretical auditing, faithful engineering implementation, and structured experiment diagnostics.
- **Persistence** lives exclusively in plain UTF-8 LF Markdown + YAML files inside the user's research repository (`research/` and `experiments/`), enabling zero-copy-paste switching across sessions, models, OSes (Windows/Linux), and agents (Codex/OMP/Antigravity).

### 1.2 Explicit Non-Goals
- No paper drafting, LaTeX formatting, or submission polishing.
- No unattended autonomous research loops, automated novelty generation, or unsupervised hyperparameter sweeps.
- No master orchestrator daemon, database, or vendor lock-in.

### 1.3 System Topology & Multi-Model Loops

```text
[Advisor] (?) ksks-ask ── Read-only progress check, knowledge-vault overview & next-step guide (anytime)

┌── Main-Line Research Track ──────────────────────────────────────────────────────────────────────────┐
│                                                                                                      │
│  [Setup Phase]   (A) ksks-explore ──▶ (B) ksks-design ──▶ (C) ksks-refine                            │
│                   Goal & Multi-Model   Overall Method      Module & Algorithm                        │
│                   Debate               Framework           Selection                                 │
│                                                                  │                                   │
│                              ┌───────────────────────────────────┘                                   │
│                              ▼                                                                       │
│  [Theory Loop]   (D) ksks-review ◀──────────────────────▶ (E) ksks-revise                            │
│                   Read-Only 7-Dim Audit                    Targeted Fixes & Ruled-Out Log            │
│                      │                                                                               │
│                      ▼ (Researcher confirms moving to experiments)                                   │
│  [Exp Loop]      (F) ksks-exp-init ──▶ (G) ksks-exp-analyze ◀─────▶ (H) ksks-exp-revise              │
│                   Plan, Code & exp-001  Bug/Protocol/Method Triage   Controlled Single-Var Runs      │
│                                           └──▶ (If core framework changes: nest D ↔ E before H)      │
│                                                                                                      │
└───────────┬───────────────────────────────────────────────────────────▲──────────────────────────────┘
            │ 1. Hit unfamiliar concept / math / paper mid-chat         │ 4. Main-line skills auto-read:
            │    Invoke (L1) ksks-mark (1-2 plain sentences + queue)    │    • Open takeaways in insights.md
            ▼                                                           │    • Relevant notes via
   [Study Queue] research/learning/items/L-NNN.md                       │      research/knowledge/index.md
            │                                                           │
            │ 2. Fresh session -> (L2) ksks-learn (Kasumin tutor)       │
            ▼                                                           │
┌── 3. Personal Knowledge Vault & Reverse-Feedback Engine ──────────────┴──────────────────────────────┐
│  • Live Deductive Human-Style Notes ((L2) ksks-learn — written as you learn, not after):             │
│      - Concept & mechanism notes: research/knowledge/concepts/K-NNN-*.md                             │
│      - Deep single-paper notes:   research/literature/notes/Pxxx-*.md (enriched across sessions)     │
│      - Unified knowledge catalog: research/knowledge/index.md                                        │
│  • Direct Note Curation & Cross-Note Synthesis ((L3) ksks-digest):                                   │
│      - Archive self-read papers directly, or synthesize notes ──▶ research/knowledge/insights.md     │
└──────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Cross-Platform, Startup Resilience & Communication Rules

### 2.1 Agent Skills Specification Rules (Mandatory)
1. **Flat Single-Level Discovery**: Every skill MUST be a flat one-level directory `<skills-root>/ksks-<name>/SKILL.md`. Both OMP and Antigravity scan one directory level deep.
2. **No Nested `SKILL.md` Files**: NEVER place any file named `SKILL.md` inside `references/`, `scripts/`, `assets/`, or `tests/` (prevents false discovery by recursive scanners).
3. **Strict Closed Frontmatter**: Use ONLY standard keys: `name`, `description`, `license`, `metadata`. Zero vendor-proprietary keys.
   - `name`: lowercase `^ksks-[a-z0-9-]+$`, exact match with parent folder name.
   - `description`: English, 120–300 chars (validated within 80–350 chars), natural academic phrasing (no internal `L0`–`L4` codes), explicitly stating WHAT, WHEN, and WHEN NOT to trigger.
4. **Self-Contained Skill Directories**: NEVER use `../` relative paths inside any `SKILL.md`. Shared Markdown references and shared Python helper scripts live in `shared/` as the Single Source of Truth (SSOT) and are pre-materialized into each skill's own `references/` and `scripts/` folders via `scripts/sync_shared.py`.
5. **Inlined Core Contracts & Zero Turn-1 `references/` Read**:
   - Each `SKILL.md` (<= 400 lines) inlines its core governance rules and canonical file templates so **Turn 1 never blocks on `read_file("references/...")`**.
   - `references/*.md` serve as optional on-demand deep references. If a sandbox or cross-directory symlink rule blocks reading `references/*.md`, the agent continues immediately with the inlined contract without retrying or stalling.
6. **Zero-Error Workspace Discovery & Smooth Stage Handoffs**:
   - Skills inspect the project root directory first before probing `research/` or `experiments/`, eliminating noisy `No such file or directory` errors on brand-new folders.
   - If a user invokes an adjacent stage skill (e.g., calling `ksks-design` on Day 1 with a raw inspiration), the skill provides immediate Turn-1 value (verifying seed papers with <= 2–3 focused searches and asking one clarifying question) while gently suggesting the canonical stage skill in one plain sentence.
7. **Language & Communication Strategy (Schema vs. Conversation Decoupling)**:
   - All `SKILL.md`, `references/*.md`, and Python script sources are written in clear **English**.
   - **Natural Academic Mirroring**: Agents converse and write prose in the researcher's active language (e.g., Simplified Chinese when prompted in Chinese) using **natural academic language** — keeping internal process codes (`L0`–`L4`, `Stage A`–`H`, `Phase F1`–`F4`, `RBAC`, `STOP & CONFIRM`, `Graveyard`, `[Literature-Fact]`) **strictly inside on-disk files** where Python parsers need them, never as corporate jargon in chat.
   - **Silent Clerical Bookkeeping**: File housekeeping (`status.md` refreshes, `Pxxx` indexing in `literature/index.md`, `ksks_tree_lint.py` checks, `discussion.md` background updates) runs silently without noisy status announcements (*"Indexed P001..."*, *"Updated status.md..."*).

### 2.2 Windows + Linux Synchronization Rules
- **Encoding & Line Endings**: All repo files and generated research artifacts MUST use **UTF-8 (without BOM)** and **LF (`\n`)** line endings (`.gitattributes` enforces `eol=lf`).
- **Path Separators**: All paths inside Markdown/YAML artifacts use POSIX forward slashes (`/`).
- **Python Runtime**: Python 3.9+ standard library ONLY (zero `pip` packages), invoked via `python3` on Linux/macOS or `python` on Windows, with manual fallbacks when shell execution is restricted.

### 2.3 Installation Matrix (`npx skills` & `scripts/install.py`)

| Platform | Linux Global Path | Windows Global Path | Notes |
| :--- | :--- | :--- | :--- |
| **Codex (IDE & CLI)** | `~/.agents/skills/ksks-*` | `%USERPROFILE%\.agents\skills\ksks-*` | Official Codex user-level skill root |
| **OMP CLI** | `~/.omp/agent/skills/ksks-*` | `%USERPROFILE%\.omp\agent\skills\ksks-*` | `install.py --doctor` checks `enableAgentsUser: true` in `~/.omp/agent/config.yml` for duplicate loading |
| **Antigravity CLI (`agy`)** | `~/.gemini/config/skills/ksks-*` | `%USERPROFILE%\.gemini\config\skills\ksks-*` | Optional `--antigravity-cli-dir` targets `~/.gemini/antigravity-cli/skills/` |
| **Project-Local** | `<repo>/.agents/skills/ksks-*` | `<repo>\.agents\skills\ksks-*` | Recognized across tools |

- **Copy Mode Recommended (`--copy` / `--mode copy`)**: Prevents cross-dotdir symlinks (`~/.gemini/... -> ~/.agents/...`) from triggering `read_file` sandbox protection boundaries in Antigravity CLI (`agy`) and avoids Windows symlink privilege errors. `install.py --doctor` automatically detects and warns about cross-boundary symlinks in `~/.gemini/`.

---

## 3. Repository Layout (`kasukasu-research`)

```text
kasukasu-research/
├── README.md                            # English README
├── README.zh-CN.md                      # Simplified Chinese README
├── DESIGN.md                            # Full technical specification (v1.1)
├── LICENSE                              # MIT License
├── .gitattributes                       # Enforces UTF-8 LF across Windows/Linux
├── .gitignore                           # Filters local dev/agent/trial artifacts before GitHub push
├── assets/                              # README illustrations (ksks01..03.jpeg)
├── shared/                              # Single Source of Truth (edit ONLY here)
│   ├── references/
│   │   ├── research-protocol.md         # Universal 11 invariants, RBAC, startup & tone rules
│   │   ├── method-tree-schema.md        # Canonical Method Tree + Graveyard schema & FSMs
│   │   └── artifact-schemas.md          # Schemas for goal, discussion, literature, review, exp
│   └── scripts/
│       ├── ksks_tree_lint.py            # Deterministic Method Tree structural & citation linter
│       ├── ksks_review_rotate.py        # Safe rotation of active review.md to cold archive/
│       ├── ksks_exp_snapshot.py         # Allocates exp-NNN, snapshots tree, records git/meta
│       └── ksks_method_diff.py          # Node-level Method Tree diff + multi-var detector
├── scripts/                             # Repo build, validation & cross-OS global installer
│   ├── sync_shared.py                   # Materializes shared/ files into all 12 skill folders
│   ├── validate_skills.py               # Strict static linter for spec & cross-agent safety
│   └── install.py                       # Cross-OS installer + --uninstall + --doctor
├── skills/                              # 12 self-contained, distributable skill directories
│   ├── ksks-ask/                        # Read-only workflow advisor & live progress router
│   │   ├── SKILL.md
│   │   └── references/research-protocol.md
│   ├── ksks-mark/                       # Mid-conversation doubt & paper bookmarking (research/learning/)
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-learn/                      # Fresh-session Kasumin study tutor & live deductive notes
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-digest/                     # Direct note archiving & cross-note synthesis into research
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-explore/                    # Goal scoping + Model A <-> Model B discussion.md loop
│   │   ├── SKILL.md
│   │   └── references/{research-protocol.md, artifact-schemas.md}
│   ├── ksks-design/                     # Overall framework & module breakdown (method-tree.md)
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md}
│   │   └── scripts/ksks_tree_lint.py
│   ├── ksks-refine/                     # Iterative module & candidate refinement
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md}
│   │   └── scripts/ksks_tree_lint.py
│   ├── ksks-review/                     # Read-only 7-dimension audit of method-tree.md
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md, review-checklist.md}
│   │   └── scripts/{ksks_tree_lint.py, ksks_review_rotate.py}
│   ├── ksks-revise/                     # Review triage & Graveyard recording
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md}
│   │   └── scripts/ksks_tree_lint.py
│   ├── ksks-exp-init/                   # Experiment plan, faithful code, map, smoke & exp-001
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md, artifact-schemas.md}
│   │   └── scripts/ksks_exp_snapshot.py
│   ├── ksks-exp-analyze/                # 3-layer failure triage (Bug vs Protocol vs Method)
│   │   ├── SKILL.md
│   │   ├── references/{research-protocol.md, method-tree-schema.md, diagnostic-playbook.md}
│   │   └── scripts/{ksks_tree_lint.py, ksks_method_diff.py}
│   └── ksks-exp-revise/                 # Controlled node-diff edits & incremental exp-NNN
│       ├── SKILL.md
│       ├── references/{research-protocol.md, method-tree-schema.md}
│       └── scripts/{ksks_method_diff.py, ksks_exp_snapshot.py}
└── tests/
    └── test_scripts.py                  # Unit test suite covering all helpers, validator & installer
```

---

## 4. Research Project Workspace & Canonical Data Contracts

### 4.1 Research Project Directory Layout (Created On Demand)

```text
<research-project>/
├── research/
│   ├── status.md                        # Lightweight session-start dashboard (<= 50 lines)
│   ├── research-goal.md                 # Original idea, research goal (Draft/Confirmed), non-goals
│   ├── discussion.md                    # Cross-model direction critique & user defense log (Open/Resolved)
│   ├── method-tree.md                   # Core Method Tree (M-* nodes) + Dead-Ends Graveyard
│   ├── review.md                        # HOT: Single active method-tree review report
│   ├── reviews/
│   │   └── archive/                     # COLD: Prior closed review rounds (not read by default)
│   │       └── review-001.md
│   ├── experiment-plan.md               # Hypotheses, baselines, compute env, Node-to-Code map
│   ├── knowledge/
│   │   ├── index.md                     # Unified catalog of deductive concept (K-NNN) & paper (Pxxx) notes
│   │   ├── concepts/                    # Deductive human-first concept & mechanism notes (K-001-*.md)
│   │   └── insights.md                  # Plain-language study takeaways feeding back into main-line stages
│   ├── learning/
│   │   ├── index.md                     # HOT: Learning queue ledger (Open / In-Progress / Closed)
│   │   └── items/                       # Per-topic L-001-*.md tickets (Closed tickets kept cold)
│   └── literature/
│       ├── index.md                     # Structured bibliography with Verification Tiers
│       ├── notes/                       # Deep reading notes for key papers only (P001-*.md)
│       └── papers/                      # Optional local PDFs / extracted texts
├── experiments/
│   ├── index.md                         # Experiment ledger across all runs
│   └── exp-001/
│       ├── method-snapshot.md           # Exact copy of method-tree.md used for exp-001
│       ├── run-meta.yaml                # Lineage, git SHA, mode, changed_nodes, status
│       ├── config.yaml                  # Actual hyperparams & fixed seeds used
│       ├── results/                     # Metrics JSON/CSV, log summaries, plots
│       └── analysis.md                  # Structured diagnostic report from ksks-exp-analyze
└── <research-codebase>/                 # Existing or newly created implementation
```

### 4.2 Cross-Model Exploration Contract (`research-goal.md` + `discussion.md`)
1. **`research/research-goal.md`**:
   - Frontmatter: `status: Draft | Confirmed`, `last_updated`, `last_updated_by`.
   - Written live as `status: Draft` during `ksks-explore` (Mode A) as soon as a preliminary direction emerges so another local agent/model can read it directly from disk without manual copy-paste; flipped to `status: Confirmed` only after explicit user confirmation.
   - Six fixed sections: `1. Original Idea (Append-Only)`, `2. Confirmed Research Goal (L0)`, `3. Scope & Explicit Non-Goals` (absorbs ruled-out early framings & boundaries clarified in debate), `4. Constraints`, `5. Open Questions` (carries surviving hard risks forward into `ksks-design`), `6. Goal Evolution Log`.
2. **`research/discussion.md`**:
   - Frontmatter: `target: research/research-goal.md`, `status: Open | Resolved`, `last_updated`.
   - Written and continuously updated by `ksks-explore` in Second-Opinion Critique & Debate Mode (Mode B) **without modifying `research-goal.md`**, capturing both the reviewing model's critiques and the researcher's counter-arguments across three fixed sections:
     - `1. Clarified & Defended Points`
     - `2. Contested Points (Unresolved Disagreements)` (records Critique, User Defense, Remaining Gap)
     - `3. Open Hard Questions`
   - Consumed automatically by `ksks-explore` back in Model A (Mode C), which skips settled points, independently verifies disputed claims (neither blind surrender nor reflexive flattery), converges with the user on the 1–2 decisive unresolved issues, updates `research-goal.md`, and sets `status: Resolved` in `discussion.md`.

### 4.3 Canonical Method Tree Schema (`research/method-tree.md`)
- **On-Disk Parser Contract**: `---` frontmatter (`method_version`, `last_updated`, `last_updated_by`, `goal_ref`), `### M-<id> <Title>` (IDs permanently decoupled from `Layer`), `- **Layer**: L0|L1|L2|L3|L4`, `- **Status**: Draft|Confirmed|Deferred-To-Exp|Needs-Revision|Deprecated`, `- **Selected**:`, candidate tags (`[Proposed]`|`[Selected]`|`[Candidate]`|`[Rejected]`|`[Superseded]`), `#### Decision Boundaries`, `#### Deferred Experimental Criteria`, `#### Experimental Evidence`, `#### Cross-Dependencies`, and bottom `## Dead-Ends & Rejected Decisions (Graveyard)` table (`D-001`, ...).
- *(Note: `L0`–`L4` and enum tokens are strictly on-disk parser fields; agents translate them into plain academic prose when speaking with the user.)*

### 4.4 Hot Review + Cold Archive (`research/review.md`) & Experiment Artifacts
- **`research/review.md` (Hot)**: Dedicated exclusively to `ksks-review` audits of `research/method-tree.md` (never overloaded for early `explore` discussions). Closed rounds rotate to `research/reviews/archive/review-NNN.md` via `ksks_review_rotate.py` with monotonically increasing `R-NNN` IDs.
- **`research/status.md` (<= 50 lines)**, **`research/literature/index.md`** (`Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory`), **`research/experiment-plan.md`** (with `Node-to-Code Mapping Table`), **`experiments/index.md`**, **`experiments/exp-NNN/run-meta.yaml`**, and **`experiments/exp-NNN/analysis.md`**.

---

## 5. Shared Governance Protocol (`shared/references/research-protocol.md`)

All 12 skills enforce **11 Hard Invariants**:
1. **Human Decision Sovereignty**: Never lock a primary design, advance stages, or alter core framework choices without explicit user confirmation.
2. **Strict Role-Based Write Separation (RBAC)**:
   - `ksks-ask` is 100% read-only across the entire workspace.
   - `ksks-mark`, `ksks-learn`, and `ksks-digest` operate exclusively on `research/learning/*`, `research/knowledge/*`, `research/literature/*`, and `research/status.md`, never directly mutating `research-goal.md`, `method-tree.md`, `review.md`, `experiments/*`, or source code; main-line skills automatically inspect `research/knowledge/index.md` and `insights.md` (`Open` items).
   - `ksks-explore` writes `research-goal.md` (`Draft`/`Confirmed`) in primary mode, and writes **only** `discussion.md` (`Open`) when acting as a second-opinion critic.
   - `ksks-review` is strictly read-only on `method-tree.md` and codebase (writing only `review.md` + `status.md`).
   - `ksks-exp-init` and `ksks-exp-revise` never modify `method-tree.md`.
   - `ksks-exp-analyze` never modifies `method-tree.md` when a failure is an `Implementation-Bug`.
3. **Progressive Grilling**: One key decision or tightly coupled cluster per turn, anchored on seed papers and <= 2–3 focused Turn-1 searches.
4. **Three-Tier Literature Acquisition & Anti-Hallucination**: Scholarly MCP / local PDFs -> Web Search/Fetch -> Honest Offline Declaration (`[UNVERIFIED]`). `Unverified-Memory` never serves as sole justification for `[Selected]` or `Blocker` claims.
5. **Epistemic Rigor**: Distinguish verified paper facts, mathematical derivations, hypotheses, and empirical logs (using natural prose in chat and structured markers on disk).
6. **Negative-Knowledge Recording**: Record discarded ideas and failure conditions in `[Rejected]`/`[Superseded]`, `Graveyard` (`D-NNN`), and `research-goal.md` (`Explicit Non-Goals`).
7. **Cold Archive Isolation**: Never proactively scan `research/reviews/archive/*`.
8. **Research Boundary Protection**: Failed experiments never silently shrink `research-goal.md`.
9. **Implementation Fidelity**: Code matches `[Selected]` modules; halt and ask the user if specs are ambiguous.
10. **Traceability & Lineage**: Every `exp-NNN` records `method-snapshot.md`, `parent_exp`, `code_git_commit`, `changed_nodes`, `multi_variable_warning`, and `config.yaml`.
11. **Language Mirroring, Natural Academic Tone & Silent Bookkeeping**: Speak the researcher's language free of `L0`–`L4` jargon, keep housekeeping invisible, and keep on-disk schema markers in canonical ASCII UTF-8 LF.

---

## 6. Summary of the 12 `ksks-*` Skills

0. **`ksks-ask` (Advisor & Router)**: Strictly read-only. Answers specific workflow questions directly in plain human language; inspects live workspace state (including `Open` `discussion.md`, `review.md`, `learning/index.md`, and `knowledge/insights.md` items) to recommend the next skill.
- **`ksks-mark` (Mid-Conversation Doubt Recorder)**: Captures unfamiliar concepts, equations, or papers raised mid-chat into `research/learning/` (`L-NNN`) with 1–2 plain-spoken sentences of immediate explanation so the active session continues cleanly.
- **`ksks-learn` (Interactive Study & Live Note-Building Tutor)**: Guides the researcher through queued (`L-NNN`) or directly specified topics/papers in a fresh session using an interactive Nakasu Kasumi ("Kasumin") tutor persona — progressively writing deductive, human-first notes (`research/knowledge/concepts/K-NNN-*.md` & `research/literature/notes/Pxxx-*.md`) as each sub-question settles, and closing mastered tickets (`Closed`).
- **`ksks-digest` (Direct Note Curation & Study-to-Research Synthesis)**: Archives self-read papers or discussions directly into deductive human-style notes without Q&A tutoring, and synthesizes findings across multiple notes into plain-language takeaways (`research/knowledge/insights.md`) that main-line skills consume automatically.
1. **`ksks-explore` (Goal Exploration & Cross-Model Debate)**:
   - *Mode A (Primary Exploration)*: Verifies seed papers, asks one scoping question per turn, saves live `Draft` `research-goal.md` early, and marks `Confirmed` upon user approval.
   - *Mode B (Second-Opinion Critique & Debate)*: Reads `research-goal.md` without modifying it, debates interactively with the user, and continuously updates `research/discussion.md` (`Clarified & Defended` / `Contested` / `Open Hard Questions`).
   - *Mode C (Cross-Model Convergence)*: Reads `discussion.md` (`Open`), skips settled defenses, independently fact-checks contested points (no blind surrender), resolves the 1–2 decisive issues with the user, folds boundaries & watch-points into `research-goal.md`, and marks `discussion.md` `Resolved`.
2. **`ksks-design` (Method Framework & Modules)**: Reads `research-goal.md` (explicitly addressing `Open Questions`), includes a smooth fast-path if invoked early on a raw idea, converges on the overall framework and module breakdown, initializes `research/method-tree.md` (`v0.1`), and silently lints via `ksks_tree_lint.py`.
3. **`ksks-refine` (Module & Algorithm Details)**: Per-module candidate survey and trade-off discussion (`Confirmed` `[Selected]` vs `Deferred-To-Exp`), cross-dependency check, and silent `ksks_tree_lint.py` validation.
4. **`ksks-review` (Read-Only Method Tree Audit)**: Audits `research/method-tree.md` across 7 dimensions (`review-checklist.md`), rotates closed rounds via `ksks_review_rotate.py`, and writes active `research/review.md`.
5. **`ksks-revise` (Review Triage & Revision)**: Prioritizes premise-breaking blockers, independently sanity-checks reviewer claims, prefers clean local fixes before framework overhauls, records discarded mechanisms in `Graveyard`, and updates `review.md`.
6. **`ksks-exp-init` (Initial Experiment Setup)**: Auto-resuming steps from baseline & fairness plan (`experiment-plan.md`) to faithful code + `Node-to-Code Mapping Table`, `ksks_exp_snapshot.py --mode init` (`exp-001`), smoke test, launch confirmation, and result archiving.
7. **`ksks-exp-analyze` (Experiment Failure Triage)**: 3-layer audit (`diagnostic-playbook.md`) checking Code/Config Fidelity and Protocol Fairness before Module-Level Method Limitations; marks buggy runs `invalid` without mutating `method-tree.md`; writes `experiments/exp-NNN/analysis.md`.
8. **`ksks-exp-revise` (Controlled Incremental Iteration)**: Runs `ksks_method_diff.py` against `parent_exp/method-snapshot.md`, enforces single-variable attribution warning when `len(changed_nodes) >= 2`, applies minimal targeted edits, snapshots `exp-NNN`, smoke-tests, launches, and archives.

---

## 7. Python Tooling & Acceptance Verification

### 7.1 Runtime & Repo Scripts
- **Bundled Helpers (`shared/scripts/`)**: `ksks_tree_lint.py`, `ksks_review_rotate.py`, `ksks_exp_snapshot.py`, `ksks_method_diff.py`.
- **Repo Build & Installer (`scripts/`)**:
  - `sync_shared.py [--check]`: Syncs 34 shared reference/script targets across all 12 skills.
  - `validate_skills.py`: Verifies 12 flat skills, closed frontmatter, zero nested `SKILL.md`, zero `../` refs, all local refs present, `<= 400` lines, UTF-8 LF, `py_compile`, zero sync drift, and zero vendor lock-in.
  - `install.py [--target all|codex|omp|antigravity|project] [--mode copy|symlink] [--uninstall] [--doctor]`: Cross-OS installer and doctor (detecting OMP `enableAgentsUser` duplicates and Antigravity cross-dotdir symlinks).

### 7.2 Acceptance Checklist

| Test ID | Verification Scenario | Pass Criteria |
| :--- | :--- | :--- |
| **A1 Static Spec** | `python scripts/validate_skills.py` | Exit `0`; 12 valid `ksks-*` skills; 0 nested `SKILL.md`; 0 `../` refs; 0 sync drift; all UTF-8 LF |
| **A2 Unit Tests** | `python -m unittest discover -s tests` | All tests pass for lint, review rotation, snapshot, diff, validator, installer, and symlink doctor |
| **A3 One-Click CLI** | `npx skills@latest add . -p --skill '*' --copy -y` | Discovers and copies all 12 self-contained `ksks-*` skills cleanly |
| **A4 Zero-Error Startup** | Invoke `ksks-design` or `ksks-explore` in an empty folder | Zero `Permission denied` on `references/*`, zero `No such file or directory`, immediate helpful response |
| **A5 Cross-Model Explore** | Draft direction with Model A -> critique & defend in Model B (`ksks-explore`) -> resume Model A | Model A writes `Draft` `research-goal.md`; Model B writes `discussion.md` without touching `research-goal.md`; Model A reads `discussion.md`, skips settled points, resolves core conflicts, and carries open risks into `Open Questions` |
| **A6 Natural Tone** | Converse across `ksks-ask`, `ksks-explore`, `ksks-design` | Natural academic language; zero `L0`–`L4` chat jargon; zero noisy *"Indexed P001"* bookkeeping lines |
| **A7 Read-Only Review & Rotation** | Run `ksks-review` twice (closing Round 1 via `ksks-revise`) | `method-tree.md` untouched by `ksks-review`; Round 1 moved to `reviews/archive/review-001.md`; monotonic `R-NNN` |
| **A8 Bug vs Method Triage** | Feed detached-gradient run into `ksks-exp-analyze` | Classified `Implementation-Bug`, marked `invalid`, `method-tree.md` untouched, routed to `ksks-exp-revise` |
| **A9 Multi-Var Warning** | Modify 2 nodes in `method-tree.md`, run `ksks-exp-revise` | `ksks_method_diff.py` flags `multi_variable_warning: true`; agent pauses and asks whether to split ablations |
