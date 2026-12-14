# KasuKasu Research (`kasukasu-research`)

**[English](README.md) | [简体中文](README.zh-CN.md)**

![Version](https://img.shields.io/badge/version-v1.0-FDD35C?style=flat-square&labelColor=2B2B2B)
![Skills](https://img.shields.io/badge/skills-8_standalone_(ksks--*)-FFE082?style=flat-square&labelColor=2B2B2B)
![Spec](https://img.shields.io/badge/spec-agentskills.io-90CAF9?style=flat-square&labelColor=2B2B2B)
![Python](https://img.shields.io/badge/python-3.9%2B_(stdlib_only)-A5D6A7?style=flat-square&labelColor=2B2B2B)
![License](https://img.shields.io/badge/license-MIT-E0E0E0?style=flat-square&labelColor=2B2B2B)

> *"Wait—how many times do I have to say don't call it `kasukasu`?! Call it Kasumin!"*

A cross-platform suite of 8 standalone, human-in-the-loop Agent Skills (`ksks-*`) for Computer Science and AI research workflows — covering initial problem scoping, literature-grounded methodology design, adversarial theoretical auditing, faithful implementation, and controlled experimental diagnostics.

Compliant with the [Agent Skills Open Specification](https://agentskills.io) and built for seamless session switching across **OpenAI Codex** (IDE & CLI), **OMP / Oh My Pi** (CLI), and **Google Antigravity CLI (`agy`)** on both **Windows** and **Linux**.

---

## Core Design Principles

- **Human Decision Sovereignty**: The researcher owns research direction, novelty framing, technical trade-offs, phase transitions (`STOP & CONFIRM`), and stopping criteria. Agents never silently lock a `[Selected]` method or mutate `L0`–`L2` decisions.
- **Standalone Skills, Shared Plain-Text State**: Much like a club of solo performers who share a clubroom rather than a single rigid unit, each `ksks-*` skill is completely independent — no master orchestrator, no background daemon, and no database. All state lives in UTF-8 LF Markdown and YAML files inside your repository (`research/` and `experiments/`).
- **Verified Literature Only**: Three-tier literature acquisition (`Verified-FullText`, `Verified-Abstract`, `Verified-Metadata`, `Unverified-Memory`). Unverified memory leads are explicitly flagged `[UNVERIFIED]` and can never serve as sole evidence for a selected method or a blocking review claim.
- **Anti-Amnesia Without Context Bloat**: Active critiques stay in a single hot `research/review.md` while closed rounds rotate into a cold `research/reviews/archive/`. Overturned ideas and their exact failure conditions are distilled into `Dead-Ends & Rejected Decisions (Graveyard)` at the bottom of `research/method-tree.md` (think of it as a sealed black-history box so future sessions never step into the same trap twice).

---

## Workflow Topology & The 8 `ksks-*` Skills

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

| Stage | Skill | Purpose | Primary Outputs |
| :---: | :--- | :--- | :--- |
| **A** | `ksks-explore` | Scope a raw CS/AI idea into a literature-grounded `L0` goal, explicit non-goals, and constraints | `research/research-goal.md`, `research/literature/index.md` |
| **B** | `ksks-design` | Design the `L1`/`L2` methodology backbone, module boundaries, and end-to-end dataflow | `research/method-tree.md` (`v0.1`) |
| **C** | `ksks-refine` | Iteratively refine `L2`/`L3`/`L4` nodes via targeted literature/code survey and candidate comparison | `research/method-tree.md`, `research/literature/*` |
| **D** | `ksks-review` | Independent, strictly read-only 7-dimension theoretical and feasibility audit | `research/review.md` (rotates closed round to `reviews/archive/`) |
| **E** | `ksks-revise` | Triage review findings (`L4 → L0` minimal-impact escalation) and distill rejected ideas to Graveyard | `research/method-tree.md`, `research/review.md` |
| **F** | `ksks-exp-init` | Multi-session F1–F4 bootstrap: baseline plan, faithful code + node map, smoke test, and `exp-001` | `research/experiment-plan.md`, codebase, `experiments/exp-001/` |
| **G** | `ksks-exp-analyze` | 3-layer failure triage separating implementation bugs (`invalid`), protocol drift, and method limits | `experiments/exp-NNN/analysis.md`, confirmed `method-tree.md` updates |
| **H** | `ksks-exp-revise` | Apply minimal node-diff code/config edits with a multi-variable warning gate and run the next `exp-NNN` | `experiments/exp-NNN/`, `experiments/index.md` |

---

## Requirements & Installation

Requires **Python 3.9+** using the standard library only (zero external `pip` packages).

### 1. Inspect Detected Targets (`--doctor`)

```bash
python scripts/install.py --doctor
```

### 2. Global Installation (Default: `--mode copy`)

```bash
# Install to all detected global agent roots (Codex, OMP, Antigravity)
python scripts/install.py --target all

# Or install to a specific platform
python scripts/install.py --target codex
python scripts/install.py --target omp
python scripts/install.py --target antigravity

# Optional: target ~/.gemini/antigravity-cli/skills specifically
python scripts/install.py --target antigravity --antigravity-cli-dir

# Optional: symlink mode on Linux/macOS
python scripts/install.py --target all --mode symlink
```

### 3. Project-Local Installation (Optional)

```bash
python scripts/install.py --target project --project-dir /path/to/odaiba-tokimeki-lab
```

### 4. Uninstall

Removes only `ksks-*` directories and leaves unrelated user skills untouched:

```bash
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
│   ├── research-goal.md           # Verbatim original idea (append-only), L0 goal, non-goals
│   ├── method-tree.md             # Canonical M-* nodes + Dead-Ends Graveyard
│   ├── review.md                  # HOT: single active review round
│   ├── reviews/archive/           # COLD: closed historical rounds (not read by default)
│   ├── experiment-plan.md         # Hypotheses, baselines, budget, Node-to-Code map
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

Shared references and runtime helper scripts live in `shared/` as the Single Source of Truth (SSOT) and are materialized into each self-contained `skills/ksks-*/` directory via `scripts/sync_shared.py`.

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

## FAQ

**Why is the repository named `kasukasu-research`?**
Officially, `ksks` is just a compact 4-letter namespace prefix that stays short in skill catalogs across Codex, OMP, and Antigravity. Unofficially, if a certain pastel-yellow club president in Odaiba asks, the `ksks` definitely stands for *Kasumin* — and yes, even the cutest research idea still has to pass `ksks-review` without fabricating citations.

---

## License

Released under the [MIT License](LICENSE).
