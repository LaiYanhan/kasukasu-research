# KasuKasu Research (`kasukasu-research`) — Full Technical Specification

**[English](DESIGN.md) | [简体中文](DESIGN.zh-CN.md)**

- **Version**: v1.0-Final
- **Skill Prefix**: `ksks-*` (8 standalone skills)
- **Target Platforms**: OpenAI Codex (IDE Extension & CLI), OMP / Oh My Pi (CLI), Google Antigravity CLI (`agy`)
- **Target OS**: Windows & Linux (cross-platform synchronized research workflows)
- **Install Scope**: Global user-level installation by default (project-level supported as optional)
- **Standard Compliance**: Agent Skills open specification (`agentskills.io`) — self-contained skill folders (`SKILL.md`, `references/`, `scripts/`), Python 3.9+ standard library only.

---

## 1. Architecture Overview & Core Paradigm

### 1.1 Collaborative Research Paradigm
- **Researcher (Human)** owns research direction, novelty framing, technical decisions, phase transitions, and stop criteria.
- **Agent** performs literature exploration, candidate discovery, theoretical auditing, faithful engineering implementation, and structured experiment diagnostics.
- **Persistence** lives exclusively in plain Markdown + YAML files inside the user's research repository (`research/` and `experiments/`), enabling seamless switching across sessions, models, OSes (Windows/Linux), and agents (Codex/OMP/Antigravity).

### 1.2 Explicit Non-Goals (v1.0)
- No paper drafting, LaTeX formatting, or submission polishing.
- No unattended autonomous research loops, automated novelty generation, or unsupervised hyperparameter sweeps.
- No master orchestrator skill, database, daemon, or model lock-in.

### 1.3 System Topology & Nested Dual Loops

```text
[Setup Phase]
  (A) ksks-explore  ──▶  (B) ksks-design  ──▶  (C) ksks-refine
   Goal & Literature      Backbone (L1/L2)      Node Refinement & Candidates
                                                        │
                    ┌───────────────────────────────────┘
                    ▼
[Theory Loop]   (D) ksks-review  ◀──────────────▶  (E) ksks-revise
                Read-Only Independent Audit         Minimal-Impact Revision +
                (Active review.md + Cold Archive)   Dead-End Distillation
                    │
                    ▼ (User confirms moving to experiments)
[Exp Bootstrap] (F) ksks-exp-init  (Multi-Session Phase Gates F1→F2→F3→F4)
                    │
                    ▼
[Exp Loop]      (G) ksks-exp-analyze  ◀──────────▶  (H) ksks-exp-revise
                Bug vs Protocol vs Method Triage    Controlled Diff & Incremental Run
                    │
                    └──▶ (If L1/L2 core mechanism changes: nest D ↔ E before H)

```

---

## 2. Cross-Platform & Specification Compliance

### 2.1 Agent Skills Specification Rules (Mandatory)
1. **Flat Single-Level Discovery**: Every skill MUST be a flat one-level directory `<skills-root>/ksks-<stage>/SKILL.md`. Both OMP and Antigravity scan only one directory level deep.
2. **No Nested `SKILL.md` Files**: NEVER place any file named `SKILL.md` inside `references/`, `scripts/`, `assets/`, or `examples/` (prevents false discovery by Codex's recursive scanner).
3. **Strict Closed Frontmatter**: Use ONLY standard fields: `name`, `description`, `license`, `metadata`. Do NOT add vendor-proprietary keys (ensures compatibility with OMP's strict validator).
   - `name`: lowercase `[a-z0-9-]`, exact match with parent folder name.
   - `description`: English, 120–300 chars, explicitly states WHAT the skill does, WHEN to trigger, and WHEN NOT to trigger (minimizes false positives and stays well within Codex's startup catalog token budget).
4. **Self-Contained Skill Directories**: NEVER use `../` relative paths inside any `SKILL.md` to reference files outside its own folder. Shared Markdown references and shared Python helper scripts live in `shared/` as the Single Source of Truth (SSOT) in the source repo, and are materialized into each skill's own `references/` and `scripts/` folders via `scripts/sync_shared.py`.
5. **Progressive Disclosure**: Keep each `SKILL.md` concise (180–350 lines). Offload detailed schemas, review checklists, and diagnostic playbooks to `references/`.
6. **Language Strategy**:
   - All `SKILL.md`, `references/*.md`, and Python script source/help text MUST be written in clear, precise **English** (maximizes cross-model instruction adherence on GPT/Gemini/Claude and minimizes token overhead).
   - **Language Mirroring Rule**: Agents MUST converse with the user and write research prose in the user's active language (e.g., Simplified Chinese when prompted in Chinese), while keeping structural Markdown keys, node IDs, and enum tokens in **canonical ASCII** so Python helper scripts parse them deterministically.

### 2.2 Windows + Linux Synchronization Rules
- **Encoding & Line Endings**: All repo files and all generated research files MUST use **UTF-8 (without BOM)** and **LF (`\n`)** line endings. Include `.gitattributes` enforcing `* text=auto eol=lf` for `.md`, `.py`, `.yaml`, `.yml`, `.json`.
- **Path Separators**: All paths written inside Markdown/YAML artifacts MUST use POSIX forward slashes (`/`) regardless of host OS.
- **Python Runtime**: All scripts MUST target **Python 3.9+ using standard library ONLY** (zero `pip` dependencies). Every `SKILL.md` must instruct the agent to invoke scripts with the platform's Python 3 executable (`python3` on Linux/macOS, `python` on Windows) and provide a graceful manual fallback if script execution is restricted in a sandbox.

### 2.3 Global Installation Target Matrix (Windows & Linux)

| Platform | Linux Global Path | Windows Global Path | Notes |
| :--- | :--- | :--- | :--- |
| **Codex (IDE & CLI)** | `~/.agents/skills/ksks-*` | `%USERPROFILE%\.agents\skills\ksks-*` | Official Codex user-level skill root |
| **OMP CLI** | `~/.omp/agent/skills/ksks-*` | `%USERPROFILE%\.omp\agent\skills\ksks-*` | If `enableAgentsUser: true` in `~/.omp/agent/config.yml`, OMP also reads `~/.agents/skills/`; `install.py --doctor` checks for duplicate loading |
| **Antigravity CLI (`agy`)** | `~/.gemini/config/skills/ksks-*` | `%USERPROFILE%\.gemini\config\skills\ksks-*` | Official unified Antigravity global skill root; optional `--antigravity-cli-dir` targets `~/.gemini/antigravity-cli/skills/` if needed |
| **Project-Local (Optional)** | `<repo>/.agents/skills/ksks-*` | `<repo>\.agents\skills\ksks-*` | Recognized by all three tools |

- **Default Install Mode**: `--mode copy` (cleanly replaces `ksks-*` directories without requiring Windows Admin/Developer Mode symlink privileges). Optional `--mode symlink` available for Linux/Unix users.

---

## 3. Repository Layout (`kasukasu-research`)

```text
kasukasu-research/
├── README.md
├── DESIGN.md
├── LICENSE
├── .gitattributes                       # Enforces LF line endings across Windows/Linux
├── shared/                              # Single Source of Truth (edit ONLY here)
│   ├── references/
│   │   ├── research-protocol.md         # Universal 11 invariants, RBAC, language & MCP rules
│   │   ├── method-tree-schema.md        # Canonical Method Tree + Graveyard schema & FSMs
│   │   └── artifact-schemas.md          # Schemas for goal, literature, review, exp-plan, exp
│   └── scripts/
│       ├── ksks_tree_lint.py            # Deterministic Method Tree structural & evidence linter
│       ├── ksks_review_rotate.py        # Safe rotation of active review.md to cold archive/
│       ├── ksks_exp_snapshot.py         # Allocates exp-NNN, snapshots tree, records git/meta
│       └── ksks_method_diff.py          # Node-level Method Tree diff + multi-var detector
├── scripts/                             # Repo build, validation & cross-OS global installer
│   ├── sync_shared.py                   # Materializes shared/ files into each skill directory
│   ├── validate_skills.py               # Strict static linter for spec & cross-agent safety
│   └── install.py                       # Cross-OS installer + --uninstall + --doctor
└── skills/                              # 8 self-contained, distributable skill directories
    ├── ksks-explore/
    │   ├── SKILL.md
    │   └── references/
    │       ├── research-protocol.md     # [synced]
    │       └── artifact-schemas.md      # [synced]
    ├── ksks-design/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [synced]
    │   │   └── method-tree-schema.md    # [synced]
    │   └── scripts/
    │       └── ksks_tree_lint.py        # [synced]
    ├── ksks-refine/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [synced]
    │   │   └── method-tree-schema.md    # [synced]
    │   └── scripts/
    │       └── ksks_tree_lint.py        # [synced]
    ├── ksks-review/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [synced]
    │   │   ├── method-tree-schema.md    # [synced]
    │   │   └── review-checklist.md      # Skill-specific 7-dimension audit guide
    │   └── scripts/
    │       ├── ksks_tree_lint.py        # [synced]
    │       └── ksks_review_rotate.py    # [synced]
    ├── ksks-revise/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [synced]
    │   │   └── method-tree-schema.md    # [synced]
    │   └── scripts/
    │       └── ksks_tree_lint.py        # [synced]
    ├── ksks-exp-init/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [synced]
    │   │   ├── method-tree-schema.md    # [synced]
    │   │   └── artifact-schemas.md      # [synced]
    │   └── scripts/
    │       └── ksks_exp_snapshot.py     # [synced]
    ├── ksks-exp-analyze/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── research-protocol.md     # [synced]
    │   │   ├── method-tree-schema.md    # [synced]
    │   │   └── diagnostic-playbook.md   # Skill-specific 3-layer failure triage guide
    │   └── scripts/
    │       ├── ksks_tree_lint.py        # [synced]
    │       └── ksks_method_diff.py      # [synced]
    └── ksks-exp-revise/
        ├── SKILL.md
        ├── references/
        │   ├── research-protocol.md     # [synced]
        │   └── method-tree-schema.md    # [synced]
        └── scripts/
            ├── ksks_method_diff.py      # [synced]
            └── ksks_exp_snapshot.py     # [synced]
```

---

## 4. Research Project Workspace & Canonical Data Contracts

### 4.1 Research Project Directory Layout (Created On Demand)

```text
<research-project>/
├── research/
│   ├── status.md                        # Lightweight session-start dashboard (<= 50 lines)
│   ├── research-goal.md                 # Original idea, confirmed L0 goal, non-goals, constraints
│   ├── method-tree.md                   # Core Method Tree + Dead-Ends Graveyard table
│   ├── review.md                        # HOT: Single active review report (latest round ONLY)
│   ├── reviews/
│   │   └── archive/                     # COLD: Prior closed rounds (DO NOT READ BY DEFAULT)
│   │       ├── review-001.md
│   │       └── review-002.md
│   ├── experiment-plan.md               # Hypotheses, baselines, compute env, Node-to-Code map
│   └── literature/
│       ├── index.md                     # Structured bibliography with Verification Tiers
│       ├── notes/                       # Deep reading notes for key papers only (P001-*.md)
│       └── papers/                      # Optional local PDFs / extracted texts
├── experiments/
│   ├── index.md                         # Experiment ledger across all runs
│   ├── exp-001/
│   │   ├── method-snapshot.md           # Exact copy of method-tree.md used for exp-001
│   │   ├── run-meta.yaml                # Lineage, git SHA, mode, changed nodes, status
│   │   ├── config.yaml                  # Actual hyperparams/config used
│   │   ├── results/                     # Metrics JSON/CSV, log summaries, plots
│   │   └── analysis.md                  # Structured diagnostic report from ksks-exp-analyze
│   └── exp-002/
│       └── ...
└── <research-codebase>/                 # Existing or newly created implementation
```

### 4.2 Canonical Method Tree Schema (`research/method-tree.md`)

> **Parser Contract**: Python helper scripts (`ksks_tree_lint.py`, `ksks_method_diff.py`) rely on the exact ASCII structural markers shown below (`---` frontmatter, `### M-<id>`, `- **Layer**:`, `- **Status**:`, `- **Selected**:`, `[Selected]`/`[Candidate]`/`[Rejected]`/`[Superseded]`/`[Proposed]`, and `## Dead-Ends & Rejected Decisions (Graveyard)`). Prose descriptions may be in any language matching the user.

#### (1) Frontmatter
```yaml
---
method_version: v0.3
last_updated: 2026-12-14
last_updated_by: ksks-refine
goal_ref: research/research-goal.md
---
```

#### (2) Decision Impact Layers (L0–L4) & Authority
Layer assignment reflects **actual decision impact in the specific study**, NOT fixed ML jargon. Node IDs (`M-1`, `M-1.1`, `M-2.1`) are **permanently decoupled from Layer**—promoting a node from `L3` to `L1` MUST NEVER change its `M-*` ID.

| Layer | Decision Scope | Required Approval Gate |
| :--- | :--- | :--- |
| `L0` | Research goal, core idea, scope & non-goals (`research-goal.md`) | Explicit user re-scoping only |
| `L1` | Core research mechanism, overall methodological framework | Dedicated discussion + explicit user confirmation |
| `L2` | Module decomposition, training stages, inter-module dataflow | Explicit user confirmation + cross-dependency audit |
| `L3` | Specific algorithms, loss functions, sampling/exploration strategies | Routine node discussion + user confirmation before `Selected` |
| `L4` | Hyperparameters, thresholds, layer widths/depths, schedules | User confirmation or within user pre-authorized sweep range |

#### (3) Finite State Machines
- **Node `Status`**: `Draft` | `Confirmed` | `Deferred-To-Exp` | `Needs-Revision` | `Deprecated`
- **Candidate Tag**: `[Proposed]` | `[Selected]` | `[Candidate]` | `[Rejected]` | `[Superseded]`

#### (4) Canonical Node Block
```markdown
### M-2.1 <Node Title>
- **Layer**: L2
- **Status**: Confirmed
- **Selected**: GRU
- **Goal**: <One-sentence objective of this node>

#### Candidates
- **GRU** [Selected]
  - Pros: ...
  - Risks: ...
  - Evidence: P003 (`Verified-FullText`), P008 (`Verified-Abstract`)
  - Rationale: ...
- **Transformer** [Candidate]
  - Pros: ...
  - Risks: ...
  - Activation Condition: Enable if GRU fails to separate long-horizon behaviors.
- **Temporal CNN** [Rejected]
  - Rejection Condition: Unsuitable under irregular variable-length sampling (current setting).

#### Decision Boundaries
- **Responsibility**: Input `(s_1, a_1, ..., s_T, a_T)` -> Output fixed-dim vector `z`.
- **Method Boundary**: Temporal encoding family locked; hidden width/depth are `L4`.
- **Dependency Boundary**: Must preserve embedding interface for `M-2.2`.

#### Deferred Experimental Criteria
- N/A (Required when `Status: Deferred-To-Exp`: define exact diagnostic metric & threshold).

#### Experimental Evidence
- `exp-001`: <Concise factual outcome referencing `experiments/exp-001/analysis.md`>

#### Cross-Dependencies
- `M-2.2`
- `M-3.1`
```

#### (5) Dead-Ends & Rejected Decisions Graveyard (Bottom of `research/method-tree.md`)
Distills high-level overturned ideas, cross-module dead ends, and deleted concepts so fresh sessions NEVER repeat failed approaches without inheriting noisy past review debates:

```markdown
## Dead-Ends & Rejected Decisions (Graveyard)

| ID | Rejected Idea / Mechanism | Failure / Rejection Condition | Re-open Trigger | Source |
| :--- | :--- | :--- | :--- | :--- |
| D-001 | End-to-end discrete CFG parsing inside actor gradient | Non-differentiable production rules caused zero-gradient collapse under small offline datasets | Only reconsider if dataset scales >10x or continuous relaxation is introduced | `review-001` / `R-002` |
```

### 4.3 Hot Review + Cold Archive Pattern (`research/review.md`)
- **`research/review.md` (Hot)**: Holds ONLY the latest review round. Frontmatter records `review_round: N`, `target_method_version: vX.Y`, `next_issue_id: R-NNN`.
- **`research/reviews/archive/review-NNN.md` (Cold)**: Stores prior completed rounds moved automatically by `ksks_review_rotate.py`. **Default rule**: Skills MUST NOT read `archive/` unless explicitly instructed by the user.
- **Standard Review Issue Block**:
```markdown
## R-004
- **Node**: `M-3.2`
- **Dimension**: Trainability
- **Severity**: Blocker | Major | Minor | Suggestion
- **Evidence Type**: Proven-Error | Grounded-Risk | Testable-Hypothesis
- **Estimated Impact Layer**: L3
- **Issue**: ...
- **Justification**: ... (cite Pxxx with verification tier or derivation)
- **Blast Radius**: `M-3.2`, `M-2.1`
- **Candidate Remedies**: 1. ... 2. ...
- **Suggested Verification**: ...
- **Status**: Open | Accepted | Partially-Accepted | Rejected | Deferred-To-Exp
- **Resolution Note**: <Filled exclusively by ksks-revise; must note where distilled if rejected/superseded>
```

### 4.4 Other Persistent Artifacts
1. **`research/status.md` (<= 50 lines)**: Current phase, active `method_version`, open review count, latest `exp_id` & status, active blockers, recommended next `ksks-*` skill. Updated at the end of every write-capable skill.
2. **`research/research-goal.md`**: Six fixed sections — `1. Original Idea (Append-Only)`, `2. Confirmed Research Goal (L0)`, `3. Scope & Explicit Non-Goals`, `4. Constraints`, `5. Open Questions`, `6. Goal Evolution Log`.
3. **`research/literature/index.md`**: Markdown table with columns `ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path`.
   - **Verification Tiers**: `Verified-FullText` | `Verified-Abstract` | `Verified-Metadata` | `Unverified-Memory`.
   - **Hard Rule**: `Unverified-Memory` items MUST be flagged `[UNVERIFIED]` and MUST NEVER serve as sole justification for a `[Selected]` candidate or a `Blocker`/`Proven-Error` review claim.
4. **`research/experiment-plan.md`**: Core Hypothesis Verification Matrix, Baselines & Reproducibility Sources, Datasets/Metrics/Fixed Controls, Compute Budget & Runtime Environment, and **Node-to-Code Mapping Table** (`Node ID | Selected | Code File & Symbol | Config Key`).
5. **`experiments/index.md`**: Ledger table (`Exp ID | Parent Exp | Mode | Method Version | Changed Nodes | Status | Primary Metrics | One-Line Takeaway`).
6. **`experiments/exp-NNN/run-meta.yaml`**:
   ```yaml
   exp_id: exp-002
   parent_exp: exp-001
   run_mode: method-revision     # init | method-revision | bug-fix | diagnostic | ablation
   method_version: v0.4
   method_snapshot: method-snapshot.md
   code_git_commit: "<sha>"
   code_git_dirty: false
   changed_nodes: ["M-2.1"]
   multi_variable_warning: false
   launch_command: ""
   status: planned               # planned | smoke-passed | running | completed | invalid
   ```

---

## 5. Shared Governance Protocol (`shared/references/research-protocol.md`)

All 8 skills MUST enforce these **11 Hard Invariants**:

1. **Human Decision Sovereignty**: Never mark a candidate `[Selected]`, never advance phases, and never mutate `L0`–`L2` decisions without explicit user confirmation (`STOP & CONFIRM`).
2. **Strict Role-Based Write Separation (RBAC)**:
   - `ksks-review` is **strictly read-only** on `method-tree.md` and codebase.
   - `ksks-exp-init` and `ksks-exp-revise` **never invent or silently alter** confirmed method mechanisms.
   - `ksks-design`, `ksks-refine`, `ksks-revise`, `ksks-exp-analyze` update `method-tree.md` **only after user confirmation**.
3. **Progressive Grilling**: Ask about **one key decision or one tightly coupled cluster per turn**. Explain literature background, mathematical intuition, and trade-offs first; always allow the user to propose a third option or request deeper investigation.
4. **Three-Tier Literature Acquisition (MCP Future-Proof) & Anti-Hallucination**:
   - *Tier 1*: Use connected scholarly MCP tools (if available in session) or user-supplied local files in `research/literature/papers/`.
   - *Tier 2*: Use agent built-in web search/fetch (if available and networked).
   - *Tier 3 (Offline Degradation)*: Explicitly notify the user that external retrieval is unavailable; ask for seed PDFs/URLs/abstracts or switching to a networked agent. NEVER fabricate paper titles, authors, arXiv IDs, or equations.
5. **Four-Way Evidence Labeling**: Clearly distinguish `[Literature-Fact]`, `[Theoretical-Derivation]`, `[Research-Hypothesis]`, and `[Empirical-Fact]` in analyses and reviews.
6. **Negative-Knowledge Distillation & Graveyard Discipline**: Before overturning an idea or rotating `review.md`, distill excluded approaches + failure/rejection conditions into node `[Rejected]`/`[Superseded]` entries or the `Dead-Ends & Rejected Decisions (Graveyard)` table.
7. **Cold Archive Isolation**: NEVER proactively scan or read `research/reviews/archive/*` unless the user explicitly asks to inspect historical raw review rounds.
8. **Research Boundary Protection**: Failed experiments MUST NOT silently alter `L0` research goals; any `L0` change requires an explicit escalation prompt.
9. **Implementation Fidelity**: Code MUST match `method-tree.md` `[Selected]` nodes. If an engineering detail reveals an under-specified theoretical mechanism, halt implementation and surface the gap to the user.
10. **Traceability & Lineage**: Every formal experiment MUST record `method-snapshot.md`, `parent_exp`, `code_git_commit`, `changed_nodes`, and `config.yaml`.
11. **Language Mirroring & Canonical ASCII Markers**: Interact and write prose in the user's language; keep all schema keys, IDs, and enum tokens in canonical ASCII; write UTF-8 LF files with POSIX `/` paths.

---

## 6. Specification of the 8 `ksks-*` Skills

### 6.1 `ksks-explore` (Stage A — Goal & Literature Exploration)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-explore
  description: Transform a vague CS/AI research idea into a literature-grounded research goal with explicit scope and non-goals in research/research-goal.md. Use when scoping a new research topic or revising L0 boundaries. Do not use for coding, debugging, or hyperparameter tuning.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: explore
    version: "1.0"
  ---
  ```
- **Reads**: User ideas, existing `research/research-goal.md`, `research/literature/index.md`, `research/status.md`.
- **Writes**: `research/research-goal.md`, `research/literature/index.md` (+ `notes/`), `research/status.md`.
- **Workflow**:
  1. Preserve original raw user idea verbatim in `Original Idea` section (never overwrite).
  2. Perform breadth literature survey along 2–3 plausible directions (following 3-tier acquisition & verification tagging).
  3. Run progressive questioning (1 branching decision per turn, each backed by concrete literature routes and applicability conditions).
  4. Lock `Confirmed Research Goal (L0)`, `Scope & Explicit Non-Goals`, and `Constraints` after explicit `STOP & CONFIRM`.
  5. Update `research-goal.md`, `literature/index.md`, `status.md`; recommend `ksks-design`.

### 6.2 `ksks-design` (Stage B — Method Backbone Design)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-design
  description: Design the high-level L1/L2 methodology backbone and initialize research/method-tree.md with clear module boundaries and dataflow. Use after research-goal.md is confirmed. Do not use for fine-grained hyperparameters or implementation code.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: design
    version: "1.0"
  ---
  ```
- **Reads**: `research/research-goal.md`, `research/literature/index.md`, `research/method-tree.md` (if updating).
- **Writes**: `research/method-tree.md`, `research/literature/index.md`, `research/status.md`.
- **Bundled Script**: `scripts/ksks_tree_lint.py`.
- **Workflow**:
  1. Propose 2–3 literature-grounded L1 frameworks explaining where the novelty intervenes and why it addresses the L0 gap.
  2. `STOP & CONFIRM`: Converge on L1 mechanism; retain strong alternatives as `[Candidate]` and discarded frameworks in `[Rejected]` or `Graveyard`.
  3. Decompose L2 modules, end-to-end dataflow/training flow, assign immutable `M-*` IDs, and define Responsibility / Method / Dependency boundaries. Defer L3/L4 details as `Draft` child nodes.
  4. Write `research/method-tree.md` (`v0.1`), run `ksks_tree_lint.py` to verify zero schema errors, update `status.md`; recommend `ksks-refine`.

### 6.3 `ksks-refine` (Stage C — Iterative Node Refinement)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-refine
  description: Refine individual technical nodes (L2/L3/L4) in research/method-tree.md via targeted literature/code survey and candidate trade-off discussion. Use when deciding specific algorithms, losses, architectures, or sampling strategies for method tree nodes.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: refine
    version: "1.0"
  ---
  ```
- **Reads**: `research/method-tree.md`, `research/research-goal.md`, `research/literature/*`.
- **Writes**: `research/method-tree.md`, `research/literature/*`, `research/status.md`.
- **Bundled Script**: `scripts/ksks_tree_lint.py`.
- **Workflow (Per-Node 5-Step Micro-Loop)**:
  1. Present `Draft`/`Needs-Revision` nodes or focus on user-selected `M-ID`; restate its goal, layer, and boundaries.
  2. Survey targeted papers/reference implementations; log findings in `literature/index.md` (and `notes/` for pivotal papers).
  3. Present 2–4 candidates (math intuition, pros/cons, failure conditions, verification tiers).
  4. `STOP & CONFIRM`: User picks `[Selected]`, proposes a new idea, skips the node, or marks it `Deferred-To-Exp` (with explicit empirical decision criteria).
  5. Audit cross-dependencies, increment `method_version`, run `ksks_tree_lint.py`, update `status.md`; when critical nodes are settled, recommend `ksks-review`.

### 6.4 `ksks-review` (Stage D — Independent Read-Only Theoretical Review)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-review
  description: Perform an independent, read-only theoretical and feasibility audit of research/method-tree.md before experiments or after major revisions, writing research/review.md. Use to check goal alignment, novelty, math soundness, compatibility, trainability, engineering cost, and testability.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: review
    version: "1.0"
  ---
  ```
- **Reads**: `research/research-goal.md`, `research/method-tree.md` (incl. `Graveyard`), `research/literature/*`, `experiments/index.md` (if mid-study). NEVER reads `reviews/archive/` unless explicitly requested.
- **Writes**: `research/review.md` (after rotating any prior round via `ksks_review_rotate.py`), `research/status.md`. **STRICTLY READ-ONLY on `method-tree.md` and source code.**
- **Bundled Scripts**: `scripts/ksks_tree_lint.py`, `scripts/ksks_review_rotate.py`.
- **Workflow**:
  1. If invoked inside a long prior design conversation, briefly note that a fresh session or different model yields stronger adversarial review, then proceed as directed.
  2. Run `ksks_tree_lint.py` to catch structural/citation issues first.
  3. If `research/review.md` exists, run `ksks_review_rotate.py` (warn if `Open` items remain; archive closed round to `research/reviews/archive/review-NNN.md` and get next `R-NNN` counter).
  4. Audit systematically across 7 dimensions (`references/review-checklist.md`): Goal Alignment, Novelty Overlap, Mathematical Soundness, Module Compatibility, Trainability, Engineering Feasibility, Experimental Testability.
  5. Write active `research/review.md` with monotonically increasing `R-NNN`, linked `M-ID`, Severity, and strict `Proven-Error` / `Grounded-Risk` / `Testable-Hypothesis` separation. Update `status.md`; recommend `ksks-revise`.

### 6.5 `ksks-revise` (Stage E — Review Triage & Method Revision)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-revise
  description: Triage open issues in research/review.md with the user, revise research/method-tree.md via minimal-impact escalation, and distill rejected ideas into the Dead-Ends Graveyard. Use after ksks-review.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: revise
    version: "1.0"
  ---
  ```
- **Reads**: Active `research/review.md`, `research/method-tree.md`, `research/research-goal.md`, `research/literature/*`.
- **Writes**: `research/method-tree.md` (incl. `Graveyard`), `research/review.md` (status & resolution notes only), `research/status.md`.
- **Bundled Script**: `scripts/ksks_tree_lint.py`.
- **Workflow**:
  1. **Critical Flaw Check First**: Surface any `Blocker` or `L0`/`L1` `Proven-Error` immediately so the user never tunes hyperparameters on a broken premise.
  2. **Independent Sanity Check**: Critically evaluate whether each `R-NNN` critique is actually valid (reviewers can be wrong!).
  3. **Minimal-Impact Triage Loop (`L4` → `L3` → `L2` → `L1` → `L0`)**: Discuss one issue/group at a time (`STOP & CONFIRM`), checking existing `[Candidate]` solutions before inventing new ones.
  4. **Mandatory Distillation**: Whenever an existing `[Selected]` method is replaced (`[Superseded]`) or a broader idea is overturned, record the exact rejection/failure condition in the node OR in `Dead-Ends & Rejected Decisions (Graveyard)` so future sessions never retry it blindly.
  5. Update `review.md` issue statuses, increment `method_version`, run `ksks_tree_lint.py`, update `status.md`; recommend another `ksks-review` (if major L1/L2 shifts) or `ksks-exp-init` / `ksks-exp-revise`.

### 6.6 `ksks-exp-init` (Stage F — Experiment Bootstrap & Initial Run)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-exp-init
  description: Convert confirmed research/method-tree.md into baseline plan, initial codebase, node-to-code mapping, smoke test, and exp-001 using multi-session phase gates. Use when transitioning from approved method design to implementation and initial experiments.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: exp-init
    version: "1.0"
  ---
  ```
- **Reads**: `research/method-tree.md`, `research/research-goal.md`, `research/review.md` (check for open `Blocker`s), `research/experiment-plan.md`, existing codebase.
- **Writes**: `research/experiment-plan.md`, codebase, `experiments/exp-001/*`, `experiments/index.md`, `research/status.md`. **NEVER silently modifies `method-tree.md`.**
- **Bundled Script**: `scripts/ksks_exp_snapshot.py`.
- **Multi-Session Phase Gates (Auto-Resumes from Latest Completed Phase)**:
  - **Phase F1 (Baseline & Plan)**: Survey baselines, official code, evaluation protocols, and compute environment; draft `research/experiment-plan.md`. **🚦 STOP & CONFIRM (Gate 1)** on baselines, metrics, and compute budget.
  - **Phase F2 (Faithful Implementation & Mapping)**: Implement strictly according to `[Selected]` nodes. If any node lacks critical mathematical/interface specs, STOP and report the gap instead of inventing mechanisms. Populate the **Node-to-Code Mapping Table** in `experiment-plan.md`. Run `ksks_exp_snapshot.py --mode init` to create `experiments/exp-001/` (`method-snapshot.md`, `run-meta.yaml`) and save `config.yaml`.
  - **Phase F3 (Smoke Test & Launch)**: Execute minimal smoke run (shapes, finite loss, non-zero gradients, logging). **🚦 STOP & CONFIRM (Gate 2)** with smoke summary & exact formal launch command. Launch run or hand off command to user; set `status: running` (safe session pause point for multi-hour GPU jobs).
  - **Phase F4 (Result Archiving)**: On resume after training finishes, archive structured metrics/logs/plots into `experiments/exp-001/results/`, set `status: completed`, update `experiments/index.md` & `status.md`; recommend `ksks-exp-analyze`.

### 6.7 `ksks-exp-analyze` (Stage G — Experiment Diagnosis & Revision Decision)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-exp-analyze
  description: Diagnose completed experiment results against method-snapshot.md, separate implementation bugs from protocol issues and method limitations, and decide next revisions with the user. Use after an experiment finishes to produce experiments/exp-NNN/analysis.md.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: exp-analyze
    version: "1.0"
  ---
  ```
- **Reads**: Target `experiments/exp-NNN/*`, `experiments/index.md`, `parent_exp`, `research/method-tree.md`, `research/experiment-plan.md`, relevant source code.
- **Writes**: `experiments/exp-NNN/analysis.md`, `experiments/index.md`, confirmed updates to `research/method-tree.md` (including `Experimental Evidence` and `Graveyard`), `research/status.md`.
- **Bundled Scripts**: `scripts/ksks_method_diff.py`, `scripts/ksks_tree_lint.py`.
- **Workflow**:
  1. **Factual Summary**: Present `[Empirical-Fact]` metrics, learning curves, seed variance, and node-level intermediate diagnostics compared against baselines and `parent_exp`.
  2. **Three-Layer Failure Triage (`references/diagnostic-playbook.md`)**:
     - *Layer 1 — Implementation Fidelity & Bug Audit*: Verify code/config actually matches `method-snapshot.md` (check leaks, detached grads, broken metrics).
     - *Layer 2 — Protocol & Baseline Fairness*: Check seed alignment, budget parity, environment drift.
     - *Layer 3 — Node-Level Method Decomposition*: Isolate which `M-ID` fails its expected intermediate behavior.
  3. **Explicit Classification & Routing (`STOP & CONFIRM`)**:
     - **Insufficient Evidence** → Propose a cheap, single-variable diagnostic micro-experiment (`run_mode: diagnostic`).
     - **`Implementation-Bug`** → Mark `exp-NNN` as `invalid` (or buggy) in `run-meta.yaml` & `experiments/index.md`, **DO NOT mutate `method-tree.md`**, document exact bugs in `analysis.md`, route to `ksks-exp-revise` (Bug-Fix mode).
     - **`Method-Limitation`** → Inspect retained `[Candidate]` alternatives for the culprit node(s) first; explain expected gains/risks; after user confirmation, update `method-tree.md` (recording exact failure conditions under `[Superseded]` or `Graveyard`) and run `ksks_tree_lint.py`.
  4. Write `analysis.md` (strictly separating Observed Facts / Causal Hypotheses / Verified Conclusions / Decision), update `experiments/index.md` & `status.md`.
  5. **Routing**: Bug-fix or `L3`/`L4` tweaks → `ksks-exp-revise`; `L1`/`L2` core mechanism changes → recommend nested `ksks-review` ↔ `ksks-revise` before `ksks-exp-revise`.

### 6.8 `ksks-exp-revise` (Stage H — Controlled Incremental Experiment Iteration)
- **Frontmatter**:
  ```yaml
  ---
  name: ksks-exp-revise
  description: Apply minimal controlled code/config changes based on the structured diff between a parent experiment snapshot and updated research/method-tree.md (or bug-fix analysis), then execute and archive the next experiment. Use after ksks-exp-analyze or ksks-revise.
  license: MIT
  metadata:
    suite: kasukasu-research
    stage: exp-revise
    version: "1.0"
  ---
  ```
- **Reads**: Current `research/method-tree.md`, `parent_exp/method-snapshot.md`, `parent_exp/analysis.md`, `research/experiment-plan.md` (Node-to-Code map), codebase.
- **Writes**: Codebase, `research/experiment-plan.md` (updated code map), `experiments/exp-NNN/*`, `experiments/index.md`, `research/status.md`. **NEVER silently modifies `method-tree.md`.**
- **Bundled Scripts**: `scripts/ksks_method_diff.py`, `scripts/ksks_exp_snapshot.py`.
- **Workflow (Supports `method-revision`, `bug-fix`, `diagnostic`, `ablation` Modes + Multi-Session Resume)**:
  1. **Deterministic Method Diff**: Run `ksks_method_diff.py <parent_exp/method-snapshot.md> research/method-tree.md` to display exact node-level `-`/`+` changes.
  2. **Multi-Variable Attribution Gate (`STOP & CONFIRM`)**: If `changed_nodes` count >= 2, explicitly warn that results cannot be attributed to a single change; ask user whether to proceed bundled (`multi_variable_warning: true`) or split into a controlled ablation sequence.
  3. **Minimal Targeted Code Edits**: Using the Node-to-Code Mapping Table, modify ONLY affected modules/configs (or diagnosed bugs in `bug-fix` mode). Lock all unrelated hyperparams, data splits, and seeds. Update Node-to-Code map.
  4. **Snapshot & Smoke Test**: Run `ksks_exp_snapshot.py --parent exp-XXX --mode <mode> --changed-nodes ...` to create `experiments/exp-NNN/` and write `config.yaml`. Run targeted smoke test.
  5. ** Launch Gate & Archive**: After user confirmation, launch or hand off command (`status: running`); on resume after completion, archive results to `experiments/exp-NNN/results/`, update `experiments/index.md` & `status.md`; recommend `ksks-exp-analyze`.

---

## 7. Python Tooling Specifications (Stdlib Only, Python 3.9+, Windows & Linux)

All scripts MUST:
- Start with `#!/usr/bin/env python3` and use `pathlib.Path`, `encoding="utf-8"`, `newline="\n"`.
- Return exit code `0` on success, non-zero on validation error, with concise machine- and human-readable output (`--json` option encouraged).

### 7.1 Skill-Bundled Runtime Helper Scripts (`shared/scripts/` → synced into skills)

1. **`ksks_tree_lint.py <path-to-method-tree.md> [--literature research/literature/index.md]`**
   - Checks: valid YAML-like frontmatter (`method_version`), unique `M-*` node IDs, valid `Layer` (`L0`–`L4`), valid `Status`, every `Confirmed` node has at least one `[Selected]` candidate matching its `- **Selected**:` field, every `Deferred-To-Exp` node fills `Deferred Experimental Criteria`, all `Cross-Dependencies` `M-*` references exist, and no `[Selected]` candidate relies solely on `Unverified-Memory` citations.
2. **`ksks_review_rotate.py [--research-dir research] [--force]`**
   - Inspects `research/review.md`. If absent, prints `next_round=1`, `next_issue_id=R-001`.
   - If present, counts `Status: Open` issues. Refuses to rotate (exit code `2`) if open items remain unless `--force` is passed.
   - Moves closed `research/review.md` to `research/reviews/archive/review-NNN.md` (zero-padded 3 digits) and outputs JSON/text summary with `archived_path`, `next_round`, and `next_issue_id` (max existing `R-NNN` + 1).
3. **`ksks_exp_snapshot.py --mode <init|method-revision|bug-fix|diagnostic|ablation> [--parent exp-001] [--changed-nodes M-2.1,M-3.1] [--research-dir research] [--exp-dir experiments]`**
   - Computes next sequential `exp-NNN` directory.
   - Copies `research/method-tree.md` → `experiments/exp-NNN/method-snapshot.md`.
   - Queries `git rev-parse HEAD` and `git status --porcelain` (gracefully writes `non-git` if repo has no git).
   - Generates `experiments/exp-NNN/run-meta.yaml` (auto-sets `multi_variable_warning: true` if `len(changed_nodes) >= 2`) and creates empty `results/` directory.
4. **`ksks_method_diff.py <old-snapshot.md> <new-method-tree.md>`**
   - Parses both files by `### M-*` blocks.
   - Outputs added nodes, removed/deprecated nodes, and modified nodes showing `- Selected` vs `+ Selected`, `Layer`/`Status` shifts, and candidate status transitions.
   - Prints `changed_nodes` list and `multi_variable_warning: true|false`.

### 7.2 Repository Build, Validation & Global Installer Scripts (`scripts/`)

1. **`scripts/sync_shared.py [--check]`**
   - Maintains an explicit sync manifest mapping each skill (`ksks-*`) to its required `shared/references/*.md` and `shared/scripts/*.py`.
   - Copies files with a generated-header banner (`<!-- GENERATED FROM shared/... -->` or `# GENERATED FROM shared/...`) in UTF-8 LF.
   - With `--check`, exits non-zero if any skill copy is missing or drifted from `shared/`.
2. **`scripts/validate_skills.py`**
   - Runs full static QA across `skills/ksks-*`:
     1. Flat 1-level skill directory structure; zero nested files named `SKILL.md`.
     2. Valid YAML frontmatter using ONLY closed standard keys (`name`, `description`, `license`, `metadata`); `name` matches folder name and `^ksks-[a-z0-9-]+$`; `description` length 80–350 chars.
     3. No `../` path traversal inside `SKILL.md`; every referenced `references/*` and `scripts/*` exists locally inside that skill.
     4. Every `SKILL.md` <= 400 lines; every `.py` compiles cleanly via `py_compile`; UTF-8 without BOM and LF line endings enforced.
     5. Runs `sync_shared.py --check` and asserts zero drift.
     6. Scans for banned vendor-hardcoded tool names or slash-syntax lock-ins.
3. **`scripts/install.py [--target all|codex|omp|antigravity|project] [--mode copy|symlink] [--project-dir PATH] [--antigravity-cli-dir] [--uninstall] [--doctor]`**
   - Cross-platform Windows + Linux global installer using `pathlib.Path.home()`.
   - Automatically invokes `sync_shared.py --check` before installing.
   - Targets:
     - `codex` → `~/.agents/skills/ksks-*`
     - `omp` → `~/.omp/agent/skills/ksks-*` (checks `~/.omp/agent/config.yml` for `enableAgentsUser: true` and warns if `codex` target already populates `~/.agents/skills/` to prevent duplicate entries)
     - `antigravity` → `~/.gemini/config/skills/ksks-*` (or `~/.gemini/antigravity-cli/skills/ksks-*` when `--antigravity-cli-dir` is passed)
     - `project` → `<project-dir>/.agents/skills/ksks-*`
     - `all` → installs to all detected global roots (`codex`, `omp`, `antigravity`).
   - `--doctor`: Reports OS, Python version, detected agent config directories, installed `ksks-*` copies, version sync status, and potential duplicate skill roots.

---

## 8. Build Execution Plan & Acceptance Verification (For the Builder AI)

### 8.1 Recommended Build Order
1. Initialize repo skeleton (`.gitattributes`, `LICENSE`, `README.md`, `DESIGN.md`).
2. Author SSOT references: `shared/references/research-protocol.md`, `method-tree-schema.md`, `artifact-schemas.md`.
3. Author skill-specific playbooks: `skills/ksks-review/references/review-checklist.md` and `skills/ksks-exp-analyze/references/diagnostic-playbook.md`.
4. Implement and unit-test all 4 helper scripts in `shared/scripts/` (`ksks_tree_lint.py`, `ksks_review_rotate.py`, `ksks_exp_snapshot.py`, `ksks_method_diff.py`).
5. Implement `scripts/sync_shared.py`, `scripts/validate_skills.py`, `scripts/install.py`.
6. Author all 8 `skills/ksks-*/SKILL.md` files (in English, enforcing Language Mirroring, explicit RBAC blocks, `STOP & CONFIRM` gates, Python script invocations with manual fallbacks, and next-step routing).
7. Run `python scripts/sync_shared.py` and `python scripts/validate_skills.py` until 0 errors / 0 warnings.
8. Add lightweight unit tests in `tests/test_scripts.py` (using Python `unittest`) covering all 4 helper scripts + `validate_skills.py` + `install.py --target project` on a temp directory, verifying full pass on Windows/Linux.

### 8.2 Acceptance Test Checklist

| Test ID | Verification Scenario | Pass Criteria |
| :--- | :--- | :--- |
| **A1 Static Spec** | Run `python scripts/validate_skills.py` | Exit `0`; 8 valid `ksks-*` skills; 0 nested `SKILL.md`; 0 `../` refs; 0 sync drift; all LF UTF-8 |
| **A2 Unit Tests** | Run `python -m unittest discover -s tests` | All tests pass for lint, review rotation, snapshot, diff (including multi-var warning), and installer |
| **A3 Trigger Isolation** | Prompt agent: "Fix the KeyError in my dataloader" | None of the 8 `ksks-*` skills activate |
| **A4 Offline Guard** | Invoke `ksks-explore` without network access | Agent declares offline status, requests PDFs/URLs, tags any leads `[UNVERIFIED]`, never fabricates citations |
| **A5 Read-Only Review & Hot/Cold Rotation** | Run `ksks-review` twice (after closing Round 1 via `ksks-revise`) | `method-tree.md` untouched by `ksks-review`; Round 1 cleanly moved to `reviews/archive/review-001.md`; `review.md` contains only Round 2 with continuing `R-NNN` IDs |
| **A6 Graveyard Anti-Amnesia** | Overturn an L1 mechanism in `ksks-revise`, start a brand-new session in another agent | New session reads only `method-tree.md` (never `archive/`), sees the `Graveyard` entry, and does NOT re-propose the overturned mechanism |
| **A7 Bug vs Method Triage** | Feed a failed run caused by detached gradients into `ksks-exp-analyze` | Classified `Implementation-Bug`, experiment marked `invalid`, `method-tree.md` NOT mutated, routed to `ksks-exp-revise` (`bug-fix`) |
| **A8 Controlled Multi-Var Warning** | Change 2 nodes in `method-tree.md`, invoke `ksks-exp-revise` | `ksks_method_diff.py` flags both nodes + `multi_variable_warning: true`; agent stops and asks user whether to split into ablations |
