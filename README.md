# KasuKasu Research (`kasukasu-research`)

A cross-platform suite of 8 standalone, human-in-the-loop Agent Skills (`ksks-*`) for Computer Science and AI research workflows — from initial idea scoping and literature-grounded methodology design to adversarial theoretical auditing, faithful implementation, and controlled experimental diagnostics.

Compliant with the [Agent Skills Open Specification](https://agentskills.io) and engineered for seamless session switching across **OpenAI Codex** (IDE & CLI), **OMP / Oh My Pi** (CLI), and **Google Antigravity CLI (`agy`)** on both **Windows** and **Linux**.

---

## Core Paradigm

- **Human Decision Sovereignty**: The researcher owns research direction, novelty framing, technical trade-off choices, phase gates (`STOP & CONFIRM`), and stop criteria.
- **Rigorous Agent Execution**: Agents conduct 3-tier verified literature surveys, candidate discovery, independent read-only theoretical reviews, deterministic method-tree linting, faithful implementation, and 3-layer failure triage (Bug vs. Protocol vs. Method).
- **Plain-Text Persistence**: All research state lives in UTF-8 LF Markdown and YAML files inside your research repository (`research/` and `experiments/`). Zero databases, zero daemons, zero vendor lock-in.
- **Anti-Amnesia Without Context Bloat**: Active theoretical critiques stay in a hot `research/review.md` (with closed rounds rotated to a cold `research/reviews/archive/`), while overturned approaches and failure conditions are distilled into node candidates and the `Dead-Ends & Rejected Decisions (Graveyard)` table in `research/method-tree.md`.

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
| :--- | :--- | :--- | :--- |
| **A** | `ksks-explore` | Scope a raw CS/AI idea into a literature-grounded L0 goal, non-goals, and constraints | `research/research-goal.md`, `research/literature/index.md` |
| **B** | `ksks-design` | Design L1/L2 methodology backbone, module boundaries, and end-to-end dataflow | `research/method-tree.md` (`v0.1`) |
| **C** | `ksks-refine` | Iteratively refine L2/L3/L4 nodes via targeted literature/code survey and candidate comparison | `research/method-tree.md`, `research/literature/*` |
| **D** | `ksks-review` | Independent, strictly read-only 7-dimension theoretical & feasibility audit | `research/review.md` (rotates prior round to `reviews/archive/`) |
| **E** | `ksks-revise` | Triage review findings (`L4 → L0` minimal impact) and distill rejected ideas to Graveyard | `research/method-tree.md`, `research/review.md` |
| **F** | `ksks-exp-init` | Multi-session F1–F4 bootstrap: baseline plan, faithful code + node map, smoke test, `exp-001` | `research/experiment-plan.md`, codebase, `experiments/exp-001/` |
| **G** | `ksks-exp-analyze` | 3-layer failure triage separating implementation bugs, protocol drift, and method limits | `experiments/exp-NNN/analysis.md`, confirmed `method-tree.md` updates |
| **H** | `ksks-exp-revise` | Controlled node-diff code/config edits with multi-variable warning gate and next run | `experiments/exp-NNN/`, `experiments/index.md` |

---

## Requirements & Installation

Requires **Python 3.9+** (standard library only; zero external `pip` packages).

### 1. Inspect Detected Targets (`--doctor`)

```bash
python scripts/install.py --doctor
```

### 2. Install Globally (Default: Copy Mode)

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
python scripts/install.py --target project --project-dir /path/to/your/research-repo
```

### 4. Uninstall

```bash
python scripts/install.py --target all --uninstall
```

### Global Target Paths

| Platform | Linux / macOS | Windows |
| :--- | :--- | :--- |
| **OpenAI Codex** | `~/.agents/skills/ksks-*` | `%USERPROFILE%\.agents\skills\ksks-*` |
| **OMP CLI** | `~/.omp/agent/skills/ksks-*` | `%USERPROFILE%\.omp\agent\skills\ksks-*` |
| **Antigravity CLI (`agy`)** | `~/.gemini/config/skills/ksks-*` (or `~/.gemini/antigravity-cli/skills/ksks-*`) | `%USERPROFILE%\.gemini\config\skills\ksks-*` |
| **Project-Local** | `<repo>/.agents/skills/ksks-*` | `<repo>\.agents\skills\ksks-*` |

---

## Research Workspace Structure

When using `ksks-*` inside a research project, artifacts are created on demand under `research/` and `experiments/`:

```text
<research-project>/
├── research/
│   ├── status.md                  # <= 50-line session-start dashboard
│   ├── research-goal.md           # Verbatim original idea, L0 goal, non-goals, constraints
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
        ├── method-snapshot.md     # Exact method-tree.md snapshot
        ├── run-meta.yaml          # Lineage, git SHA, mode, changed_nodes, status
        ├── config.yaml            # Hyperparameters and runtime config
        ├── results/               # Metrics, logs, plots
        └── analysis.md            # Diagnostic report from ksks-exp-analyze
```

---

## Repository Development & Verification

Shared references and runtime helper scripts live in `shared/` as the Single Source of Truth (SSOT) and are materialized into each self-contained `skills/ksks-*/` folder via `scripts/sync_shared.py`.

```bash
# 1. Materialize shared/ references and scripts into skills/ksks-*/
python scripts/sync_shared.py

# 2. Run strict static spec & cross-platform validation
python scripts/validate_skills.py

# 3. Run unit tests across all helper scripts, validator, and installer
python -m unittest discover -s tests
```

See [`DESIGN.md`](DESIGN.md) for the complete technical specification.

---

## License

Released under the [MIT License](LICENSE).
