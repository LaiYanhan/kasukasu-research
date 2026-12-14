# Seven-Dimension Theoretical & Feasibility Review Checklist

Reference audit guide for `ksks-review`. Apply every dimension systematically to `research/method-tree.md`, `research/research-goal.md`, `research/literature/index.md`, and (if mid-study) `experiments/index.md`.

---

## 1. Evidence & Severity Calibration Rules

Before writing any `## R-NNN` issue block, calibrate its `Evidence Type` and `Severity` strictly:

### 1.1 `Evidence Type` Definitions
- `Proven-Error`: Demonstrable mathematical contradiction, dimensional/interface mismatch, gradient disconnection, objective degeneracy (e.g., trivial zero-loss collapse), or direct refutation by a verified paper (`Verified-FullText` / `Verified-Abstract`) or logged experiment (`exp-NNN`). **Never assign `Proven-Error` from `Unverified-Memory` citations or intuition alone.**
- `Grounded-Risk`: Concrete failure mode backed by literature precedent (`[Literature-Fact]`) or analytical reasoning (`[Theoretical-Derivation]`) that depends on data regime, scale, or conditioning.
- `Testable-Hypothesis`: Plausible vulnerability where theoretical analysis alone cannot settle whether the effect dominates (`[Research-Hypothesis]`); requires a concrete diagnostic metric or ablation in `Suggested Verification`.

### 1.2 `Severity` Definitions
- `Blocker`: Must be resolved before running formal experiments. Guarantees invalid results, non-trainability, broken goal alignment, or direct duplication of known prior work without differentiation.
- `Major`: High probability of degrading core performance or confounding attribution across modules; strongly recommended to resolve or explicitly mark `Deferred-To-Exp` with diagnostic thresholds.
- `Minor`: Localized sub-optimality, missing edge-case specification, or mild efficiency overhead that will not invalidate the core hypothesis check.
- `Suggestion`: Optional simplification, cleaner baseline control, or diagnostic probe idea.

---

## 2. The Seven Audit Dimensions

### Dimension 1 — `Goal-Alignment` (L0 vs. L1/L2)
- Does the `L1` core mechanism directly attack the bottleneck stated in `Confirmed Research Goal (L0)` (`research/research-goal.md`)?
- Could all `Confirmed` modules succeed technically while failing to answer the core research question?
- Does any node quietly violate `Scope & Explicit Non-Goals` or `Constraints` (e.g., requiring privileged oracle labels at test time or exceeding stated compute/data limits)?

### Dimension 2 — `Novelty-Overlap`
- Cross-check `[Selected]` mechanisms across `M-*` nodes against `research/literature/index.md` and perform targeted verification searches if coverage looks thin.
- Is the proposed `L1`/`L2` combination genuinely distinct from closest prior work, or is it an already-published variant under renamed terminology?
- If novelty relies on composing known components, is there a concrete interaction mechanism explaining why naive composition previously failed?

### Dimension 3 — `Mathematical-Soundness`
- Are objective functions bounded below, properly normalized, and free of trivial degenerate optima (e.g., representation collapse `z = const`, KL divergence blow-up, reward hacking)?
- Do probabilistic assumptions (independence, Markov property, stationarity, support coverage) hold in the problem setting?
- Are estimators consistent and unbiased (or is bias bounded and justified)? Check stop-gradient placements and variational bounds carefully.

### Dimension 4 — `Module-Compatibility`
- Trace tensor/data shapes, value ranges, probability simplex constraints, and conditioning variables across every edge in `#### Cross-Dependencies`.
- Check `Decision Boundaries` (`Responsibility`, `Method Boundary`, `Dependency Boundary`) of connected `M-*` nodes:
  - Does upstream output distribution match downstream input assumptions (e.g., normalized unit-sphere embeddings fed into an unscaled Euclidean distance loss)?
  - Do training stages (`L2`) have circular dependencies or mismatched update cadences?
- Check `## Dead-Ends & Rejected Decisions (Graveyard)`: does any newly `[Selected]` node accidentally re-introduce a mechanism or assumption already invalidated in `D-NNN`?

### Dimension 5 — `Trainability`
- Trace gradient flow end-to-end through every differentiable and discrete boundary (e.g., `argmax`, hard thresholding, Top-K routing, sampling without reparameterization, high-variance score-function estimators).
- Check multi-loss balancing: can one fast-saturating auxiliary loss drown out primary task gradients or destabilize early warmup?
- Assess sample-efficiency vs. dataset scale in `research-goal.md` (`Constraints`).

### Dimension 6 — `Engineering-Feasibility`
- Estimate asymptotic time and GPU memory complexity (`O(B * T^2 * d)`, inner-loop rollouts, pairwise similarity matrices, dual reference models in VRAM) against the user's hardware budget in `research-goal.md`.
- Identify under-specified nodes where an engineer would be forced to guess critical algorithmic details during `ksks-exp-init`.
- Flag fragile external dependencies (unavailable datasets, closed-source baselines without reproducible checkpoints).

### Dimension 7 — `Experimental-Testability`
- Does every core `L1`/`L2` claim admit a falsifiable intermediate metric (beyond a single final benchmark score)?
- For every node with `Status: Deferred-To-Exp`, verify that `#### Deferred Experimental Criteria` defines a quantitative metric and clear decision threshold.
- Can gains from `[Selected]` nodes be isolated cleanly via single-node ablations against retained `[Candidate]` baselines?

---

## 3. Pre-Write Quality Gate for `research/review.md`

1. Every issue `## R-NNN` links to at least one specific `M-*` node (or `L0` for goal-alignment gaps) and lists its full `Blast Radius`.
2. `R-NNN` numbering continues monotonically from `next_issue_id` output by `ksks_review_rotate.py` (never reuse archived IDs).
3. Every `Blocker` or `Major` issue proposes at least two concrete `Candidate Remedies` (checking existing `[Candidate]` backups in `method-tree.md` first) plus a `Suggested Verification`.
4. `research/method-tree.md` and source code files remain **100% untouched** (`ksks-review` is strictly read-only on method and code).
