# KasuKasu Research (`kasukasu-research`)

**[English](README.md) | [简体中文](README.zh-CN.md)**

![Version](https://img.shields.io/badge/version-v1.3-FDD35C?style=flat-square&labelColor=2B2B2B)
![Skills](https://img.shields.io/badge/skills-12_standalone_(ksks--*)-FFE082?style=flat-square&labelColor=2B2B2B)
![Install](https://img.shields.io/badge/npx-skills%40latest_add-90CAF9?style=flat-square&labelColor=2B2B2B)
![Python](https://img.shields.io/badge/python-3.9%2B_(stdlib_only)-A5D6A7?style=flat-square&labelColor=2B2B2B)
![License](https://img.shields.io/badge/license-MIT-E0E0E0?style=flat-square&labelColor=2B2B2B)

> *"Wait—how many times do I have to say don't call it `kasukasu`?! Call it Kasumin!"*

<p align="center">
  <img src="assets/ksks01.jpeg" alt="KasuKasu Research — turning scattered ideas into structured research" width="240" />
</p>

A cross-platform suite of 12 standalone, human-in-the-loop Agent Skills (`ksks-*`) for Computer Science and AI research workflows — covering initial problem scoping, literature-grounded methodology design, adversarial theoretical auditing, faithful implementation, controlled experimental diagnostics, personal knowledge-vault building & synthesis (`ksks-mark`, `ksks-learn`, `ksks-digest`), and live workflow routing (`ksks-ask`).

Compliant with the [Agent Skills Open Specification](https://agentskills.io), installable in one command via `npx skills@latest add`, and built for seamless session switching across **OpenAI Codex** (IDE & CLI), **OMP / Oh My Pi** (CLI), **Google Antigravity CLI (`agy`)**, Claude Code, Cursor, and other compatible coding agents on **Windows** and **Linux**.

---

## Core Design Principles

- **Human Decision Sovereignty**: The researcher owns research direction, novelty framing, technical trade-offs, stage transitions, and stopping criteria. Agents never silently lock a primary method or alter your core framework without explicit confirmation.
- **Standalone Skills, Shared Plain-Text State**: Much like a club of solo performers who share a clubroom rather than a single rigid unit, each `ksks-*` skill is completely independent — no master orchestrator, no background daemon, and no database. All state lives in UTF-8 LF Markdown and YAML files inside your repository (`research/` and `experiments/`).
- **Verified Literature Only**: Three-tier literature acquisition (`Verified-FullText`, `Verified-Abstract`, `Verified-Metadata`, `Unverified-Memory`). Unverified memory leads are explicitly flagged `[UNVERIFIED]` and can never serve as sole evidence for a selected method or a blocking review claim.
- **Anti-Amnesia Without Context Bloat**: Active critiques stay in a single hot `research/review.md` while closed rounds rotate into a cold `research/reviews/archive/`. Overturned ideas and their exact failure conditions are distilled into `Dead-Ends & Rejected Decisions (Graveyard)` at the bottom of `research/method-tree.md` (a sealed black-history box so future sessions never step into the same trap twice).

---

## Workflow Topology & The 12 `ksks-*` Skills

<p align="center">
  <img src="assets/ksks02.jpeg" alt="Growing the Method Tree" width="220" />
</p>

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

| Stage | Skill | Purpose | Primary Outputs |
| :---: | :--- | :--- | :--- |
| **?** | `ksks-ask` | Read-only advisor: answer workflow questions, inspect live progress, and recommend what to run next | None (strictly read-only) |
| **L1** | `ksks-mark` | Mid-chat doubt recorder: queue unfamiliar concepts/papers (`L-NNN`) + 1–2 plain-spoken explanation sentences | `research/learning/index.md`, `research/learning/items/L-NNN-*.md` |
| **L2** | `ksks-learn` | Fresh-session Kasumin study tutor: progressively write deductive human-style notes while studying & close `L-NNN` | `research/knowledge/concepts/*`, `research/literature/notes/*`, `learning/*` |
| **L3** | `ksks-digest` | Direct paper/topic note archiving + cross-note synthesis feeding plain-language takeaways back into main research | `research/knowledge/index.md`, `research/knowledge/insights.md` |
| **A** | `ksks-explore` | Scope a raw CS/AI idea into a literature-grounded research goal (supports multi-model critique & debate via `discussion.md`) | `research/research-goal.md`, `research/discussion.md`, `research/literature/index.md` |
| **B** | `ksks-design` | Design the overall methodology framework, module boundaries, and end-to-end dataflow | `research/method-tree.md` (`v0.1`) |
| **C** | `ksks-refine` | Iteratively decide specific module algorithms, losses, and architectures via paper/code comparisons | `research/method-tree.md`, `research/literature/*` |
| **D** | `ksks-review` | Independent, strictly read-only 7-dimension theoretical and feasibility audit | `research/review.md` (archives closed prior rounds) |
| **E** | `ksks-revise` | Walk through review findings (preferring clean local fixes first) and record ruled-out ideas | `research/method-tree.md`, `research/review.md` |
| **F** | `ksks-exp-init` | Step-by-step bootstrap: baseline plan, faithful code + module map, smoke test, and `exp-001` | `research/experiment-plan.md`, codebase, `experiments/exp-001/` |
| **G** | `ksks-exp-analyze` | 3-layer failure triage separating implementation bugs (`invalid`), protocol drift, and method limits | `experiments/exp-NNN/analysis.md`, confirmed `method-tree.md` updates |
| **H** | `ksks-exp-revise` | Apply minimal diff edits relative to a parent run, guarding against confounding multiple changes | `experiments/exp-NNN/`, `experiments/index.md` |

---

## Installation

### Option 1 — One-Click Install via `npx skills` (Recommended)

Every `skills/ksks-*/` directory is pre-synced and self-contained, so [`skills`](https://skills.sh) can install the entire suite (or individual skills) directly from GitHub or a local checkout:

```bash
# One-click global install of all 12 ksks-* skills (--copy avoids cross-dir symlink sandbox blocks in agy & Windows)
npx skills@latest add <owner>/kasukasu-research -g --skill '*' --copy -y

# Interactive install from GitHub (replace <owner> with the GitHub repository owner)
npx skills@latest add <owner>/kasukasu-research --copy

# Install only specific agents or a single skill (e.g., ksks-ask)
npx skills@latest add <owner>/kasukasu-research -g -a codex antigravity --skill '*' --copy -y
npx skills@latest add <owner>/kasukasu-research -g --skill ksks-ask --copy -y

# List all available skills in the repository without installing
npx skills@latest add <owner>/kasukasu-research --list
```

*(Tip: Always pass `--copy` when targeting Antigravity CLI (`agy`) or Windows — default symlinks pointing from `~/.gemini/config/skills/` into `~/.agents/skills/` can hit `read_file` sandbox protection boundaries when opening skill subfiles.)*

*(Note: The bundled deterministic helper scripts inside `ksks-design`, `ksks-refine`, `ksks-review`, `ksks-revise`, `ksks-exp-init`, `ksks-exp-analyze`, and `ksks-exp-revise` use **Python 3.9+ standard library only**, with built-in manual fallbacks if shell execution is restricted.)*

### Option 2 — Zero-Node Python Installer (`scripts/install.py`)

For Linux GPU servers or offline environments without Node.js/npm, use the built-in Python 3.9+ installer (which also checks OMP `enableAgentsUser` duplicate-loading settings):

```bash
# 1. Inspect detected agent roots and duplicate-loading status
python scripts/install.py --doctor

# 2. Install globally to all detected targets (Codex, OMP, Antigravity)
python scripts/install.py --target all

# Or target a single platform / mode
python scripts/install.py --target codex
python scripts/install.py --target omp
python scripts/install.py --target antigravity
python scripts/install.py --target antigravity --antigravity-cli-dir
python scripts/install.py --target all --mode symlink

# 3. Project-local installation
python scripts/install.py --target project --project-dir /path/to/odaiba-tokimeki-lab

# 4. Uninstall (removes only ksks-* folders)
python scripts/install.py --target all --uninstall
```

### Target Paths

| Platform | Linux / macOS | Windows |
| :--- | :--- | :--- |
| **OpenAI Codex** | `~/.agents/skills/ksks-*` | `%USERPROFILE%\.agents\skills\ksks-*` |
| **OMP CLI** | `~/.omp/agent/skills/ksks-*` | `%USERPROFILE%\.omp\agent\skills\ksks-*` |
| **Antigravity CLI (`agy`)** | `~/.gemini/config/skills/ksks-*` *(or `~/.gemini/antigravity-cli/skills/ksks-*`)* | `%USERPROFILE%\.gemini\config\skills\ksks-*` |
| **Project-Local** | `<repo>/.agents/skills/ksks-*` | `<repo>\.agents\skills\ksks-*` |

---

## Research Workspace Layout

When using `ksks-*` inside a research project, artifacts are created on demand under `research/` and `experiments/`:

```text
<research-project>/
├── research/
│   ├── status.md                  # <= 50-line session-start dashboard
│   ├── research-goal.md           # Verbatim original idea (append-only), research goal, non-goals
│   ├── discussion.md              # Cross-model direction critique & user defense log (Open/Resolved)
│   ├── method-tree.md             # Canonical M-* nodes + Dead-Ends Graveyard
│   ├── review.md                  # HOT: single active review round
│   ├── reviews/archive/           # COLD: closed historical rounds (not read by default)
│   ├── experiment-plan.md         # Hypotheses, baselines, budget, Node-to-Code map
│   ├── knowledge/
│   │   ├── index.md               # Unified catalog of deductive concept (K-NNN) & paper (Pxxx) notes
│   │   ├── concepts/              # Deductive human-first concept & mechanism notes
│   │   └── insights.md            # Plain-language study takeaways feeding back into main research
│   ├── learning/
│   │   ├── index.md               # Learning queue ledger (Open / In-Progress / Closed)
│   │   └── items/                 # Per-topic L-001-*.md study tickets & distilled takeaways
│   └── literature/
│       ├── index.md               # Bibliography with Verification Tiers
│       ├── notes/                 # Deep notes for pivotal papers (P001-*.md)
│       └── papers/                # Local PDFs or extracted texts
└── experiments/
    ├── index.md                   # Cross-run experiment ledger
    └── exp-001/
        ├── method-snapshot.md     # Exact method-tree.md snapshot at launch
        ├── run-meta.yaml          # Lineage, git SHA, mode, changed_nodes, status
        ├── config.yaml            # Hyperparameters and fixed seeds
        ├── results/               # Metrics, logs, plots
        └── analysis.md            # Diagnostic report from ksks-exp-analyze
```

---

## Development & Verification

Shared references and runtime helper scripts live in `shared/` as the Single Source of Truth (SSOT) and are materialized into each self-contained `skills/ksks-*/` directory via `scripts/sync_shared.py`. Always run `sync_shared.py` and `validate_skills.py` before pushing to GitHub so `npx skills@latest add` consumers get synchronized copies.

```bash
# 1. Materialize shared/ references and scripts into skills/ksks-*/
python scripts/sync_shared.py

# 2. Run strict static spec & cross-platform validation
python scripts/validate_skills.py

# 3. Run unit tests across all helper scripts, validator, and installer
python -m unittest discover -s tests
```

See [`DESIGN.md`](DESIGN.md) for the full technical specification.

---

## Quick Help & FAQ

<p align="center">
  <img src="assets/ksks03.jpeg" alt="Unsure which skill to invoke next? Ask ksks-ask" width="210" />
</p>

**Not sure which skill to run right now?**
Invoke **`ksks-ask`** (e.g., *"Use `ksks-ask` to check my current research progress and tell me what to run next"*). It inspects `research/` and `experiments/` in strictly read-only mode, explains how the stages fit together, and hands you a ready-to-use prompt for the next step.

**Why is the repository named `kasukasu-research`?**
Just the author's personal agenda (

---

## License

Released under the [MIT License](LICENSE).
