#!/usr/bin/env python3
"""Unit tests for kasukasu-research helper scripts, validator, and installer."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
for extra_dir in (REPO_ROOT / "shared" / "scripts", REPO_ROOT / "scripts"):
    if str(extra_dir) not in sys.path:
        sys.path.insert(0, str(extra_dir))

import install  # noqa: E402
import ksks_exp_snapshot  # noqa: E402
import ksks_method_diff  # noqa: E402
import ksks_review_rotate  # noqa: E402
import ksks_tree_lint  # noqa: E402
import sync_shared  # noqa: E402
import validate_skills  # noqa: E402


VALID_LITERATURE_MD = """# Literature Index

| ID | Year | Title / Short Name | Source / URL | Verification Tier | One-Line Takeaway | Linked Nodes | Local Path |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P001 | 2023 | Verified Paper One | https://arxiv.org/abs/2301.00001 | `Verified-FullText` | Core recurrent encoder baseline | `M-1`, `M-2.1` | `-` |
| P002 | 2024 | Memory Paper [UNVERIFIED] | `Unverified` | `Unverified-Memory` | [UNVERIFIED] Unchecked memory lead | `M-2.1` | `-` |
"""

VALID_METHOD_TREE_MD = """---
method_version: v0.2
last_updated: 2026-12-14
last_updated_by: ksks-refine
goal_ref: research/research-goal.md
---

# Method Tree: Test Project

### M-1 Core Framework
- **Layer**: L1
- **Status**: Confirmed
- **Selected**: Contrastive Latent Policy
- **Goal**: Learn predictive latent state representations aligned with action selection.

#### Candidates
- **Contrastive Latent Policy** [Selected]
  - Pros: Avoids pixel reconstruction overhead.
  - Risks: Collapse without proper negatives.
  - Evidence: P001 (`Verified-FullText`)
  - Rationale: Matches compute budget.
- **World Model Reconstruction** [Rejected]
  - Rejection Condition: Exceeds single-GPU VRAM constraint.

#### Decision Boundaries
- **Responsibility**: End-to-end latent representation + policy training objective.
- **Method Boundary**: Locks contrastive framework.
- **Dependency Boundary**: Connects `M-2.1` and `M-3.1`.

#### Deferred Experimental Criteria
- N/A

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-2.1`
- `M-3.1`

### M-2.1 Sequence Encoder
- **Layer**: L2
- **Status**: Confirmed
- **Selected**: GRU
- **Goal**: Encode variable-length history into `z_t`.

#### Candidates
- **GRU** [Selected]
  - Pros: Stable small-sample optimization.
  - Risks: Long-horizon decay.
  - Evidence: P001 (`Verified-FullText`)
  - Rationale: Strong inductive bias.
- **Transformer** [Candidate]
  - Pros: Long-horizon attention.
  - Risks: Overfitting on <50k episodes.
  - Activation Condition: Switch if horizons > 150 steps collapse.

#### Decision Boundaries
- **Responsibility**: History prefix -> `z_t`.
- **Method Boundary**: Recurrent architecture family.
- **Dependency Boundary**: Outputs unit-normalized `z_t` to `M-3.1`.

#### Deferred Experimental Criteria
- N/A

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-1`
- `M-3.1`

### M-3.1 Auxiliary Regularizer
- **Layer**: L3
- **Status**: Deferred-To-Exp
- **Selected**: None
- **Goal**: Prevent latent variance collapse.

#### Candidates
- **InfoNCE** [Candidate]
  - Pros: Explicit negative repulsion.
  - Risks: Batch-size sensitivity.
  - Activation Condition: Compare in exp-001 vs VICReg.
- **VICReg** [Candidate]
  - Pros: No negative mining required.
  - Risks: Hyperparameter coupling.
  - Activation Condition: Compare in exp-001 vs InfoNCE.

#### Decision Boundaries
- **Responsibility**: Regularize `z_t` covariance.
- **Method Boundary**: Auxiliary loss term only.
- **Dependency Boundary**: Consumes `M-2.1` outputs.

#### Deferred Experimental Criteria
- Select VICReg if effective rank > 32 with batch size 64; otherwise select InfoNCE.

#### Experimental Evidence
- None yet.

#### Cross-Dependencies
- `M-2.1`

## Dead-Ends & Rejected Decisions (Graveyard)

| ID | Rejected Idea / Mechanism | Failure / Rejection Condition | Re-open Trigger | Source |
| :--- | :--- | :--- | :--- | :--- |
| D-001 | Pixel-level diffusion world model | Exceeds 24GB VRAM budget by 3x | Only if multi-GPU node available | `ksks-design` |
"""


def write_lf(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


class TestTreeLint(unittest.TestCase):
    def test_valid_tree_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tree_path = root / "research" / "method-tree.md"
            lit_path = root / "research" / "literature" / "index.md"
            write_lf(tree_path, VALID_METHOD_TREE_MD)
            write_lf(lit_path, VALID_LITERATURE_MD)

            res = ksks_tree_lint.lint_method_tree(tree_path)
            self.assertTrue(res["ok"], msg=f"Unexpected lint errors: {res['errors']}")
            self.assertEqual(res["node_count"], 3)
            self.assertEqual(res["method_version"], "v0.2")

    def test_catches_unverified_memory_sole_citation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tree_path = root / "research" / "method-tree.md"
            lit_path = root / "research" / "literature" / "index.md"
            bad_tree = VALID_METHOD_TREE_MD.replace(
                "Evidence: P001 (`Verified-FullText`)",
                "Evidence: P002 (`Unverified-Memory`)",
                1,
            )
            write_lf(tree_path, bad_tree)
            write_lf(lit_path, VALID_LITERATURE_MD)

            res = ksks_tree_lint.lint_method_tree(tree_path)
            self.assertFalse(res["ok"])
            self.assertTrue(
                any("Unverified-Memory" in err for err in res["errors"]),  # type: ignore[union-attr]
                msg=f"Expected Unverified-Memory error, got: {res['errors']}",
            )

    def test_catches_selected_mismatch_broken_dep_and_deferred_criteria(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tree_path = root / "research" / "method-tree.md"
            bad_tree = (
                VALID_METHOD_TREE_MD.replace("- **Selected**: GRU", "- **Selected**: LSTM")
                .replace(
                    "- Select VICReg if effective rank > 32 with batch size 64; otherwise select InfoNCE.",
                    "- N/A",
                )
                .replace("- `M-3.1`", "- `M-9.9`", 1)
            )
            write_lf(tree_path, bad_tree)

            res = ksks_tree_lint.lint_method_tree(tree_path)
            self.assertFalse(res["ok"])
            joined = "\n".join(res["errors"])  # type: ignore[arg-type]
            self.assertIn("does not match '[Selected]' candidate", joined)
            self.assertIn("Deferred Experimental Criteria", joined)
            self.assertIn("M-9.9", joined)


class TestReviewRotate(unittest.TestCase):
    def test_absent_review_returns_round_one(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rdir = Path(tmp) / "research"
            rdir.mkdir(parents=True)
            code, payload = ksks_review_rotate.rotate_review(rdir)
            self.assertEqual(code, 0)
            self.assertFalse(payload["rotated"])
            self.assertEqual(payload["next_round"], 1)
            self.assertEqual(payload["next_issue_id"], "R-001")

    def test_refuses_open_issues_and_rotates_when_closed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rdir = Path(tmp) / "research"
            review_md = rdir / "review.md"
            open_review = """---
review_round: 1
target_method_version: v0.2
next_issue_id: R-003
---

# Review Round 1

## R-001
- **Node**: `M-2.1`
- **Status**: Accepted

## R-002
- **Node**: `M-3.1`
- **Status**: Open
"""
            write_lf(review_md, open_review)

            # Must refuse with exit code 2 when Open items remain
            code, payload = ksks_review_rotate.rotate_review(rdir, force=False)
            self.assertEqual(code, 2)
            self.assertEqual(payload["open_issues"], ["R-002"])
            self.assertTrue(review_md.is_file())

            # Close R-002 and rotate cleanly
            closed_review = open_review.replace("- **Status**: Open", "- **Status**: Rejected")
            write_lf(review_md, closed_review)
            code2, payload2 = ksks_review_rotate.rotate_review(rdir, force=False)
            self.assertEqual(code2, 0)
            self.assertTrue(payload2["rotated"])
            self.assertFalse(review_md.exists())
            archived = rdir / "reviews" / "archive" / "review-001.md"
            self.assertTrue(archived.is_file())
            self.assertEqual(payload2["next_round"], 2)
            self.assertEqual(payload2["next_issue_id"], "R-003")

            # Idempotent check before Round 2 review.md is written
            code3, payload3 = ksks_review_rotate.rotate_review(rdir, force=False)
            self.assertEqual(code3, 0)
            self.assertEqual(payload3["next_round"], 2)
            self.assertEqual(payload3["next_issue_id"], "R-003")


class TestExpSnapshotAndMethodDiff(unittest.TestCase):
    def test_snapshot_allocation_and_multi_var_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rdir = root / "research"
            edir = root / "experiments"
            write_lf(rdir / "method-tree.md", VALID_METHOD_TREE_MD)

            code1, p1 = ksks_exp_snapshot.create_snapshot(
                mode="init",
                parent_exp=None,
                changed_nodes=[],
                research_dir=rdir,
                exp_dir=edir,
            )
            self.assertEqual(code1, 0)
            self.assertEqual(p1["exp_id"], "exp-001")
            self.assertFalse(p1["multi_variable_warning"])
            self.assertEqual(p1["code_git_commit"], "non-git")
            self.assertTrue((edir / "exp-001" / "method-snapshot.md").is_file())
            self.assertTrue((edir / "exp-001" / "run-meta.yaml").is_file())
            self.assertTrue((edir / "exp-001" / "results").is_dir())

            code2, p2 = ksks_exp_snapshot.create_snapshot(
                mode="method-revision",
                parent_exp="exp-001",
                changed_nodes=["M-2.1", "M-3.1"],
                research_dir=rdir,
                exp_dir=edir,
            )
            self.assertEqual(code2, 0)
            self.assertEqual(p2["exp_id"], "exp-002")
            self.assertTrue(p2["multi_variable_warning"])
            meta_text = (edir / "exp-002" / "run-meta.yaml").read_text(encoding="utf-8")
            self.assertIn("multi_variable_warning: true", meta_text)

    def test_method_diff_single_and_multi_variable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            old_snap = root / "old.md"
            evidence_only = root / "evidence_only.md"
            single_change = root / "single.md"
            multi_change = root / "multi.md"

            write_lf(old_snap, VALID_METHOD_TREE_MD)

            # Appending only Experimental Evidence should not flag a method change
            ev_text = VALID_METHOD_TREE_MD.replace(
                "#### Experimental Evidence\n- None yet.",
                "#### Experimental Evidence\n- `exp-001`: Baseline verified at 74.2%.",
                1,
            )
            write_lf(evidence_only, ev_text)
            c0, d0 = ksks_method_diff.diff_trees(old_snap, evidence_only)
            self.assertEqual(c0, 0)
            self.assertEqual(d0["changed_nodes"], [])
            self.assertFalse(d0["multi_variable_warning"])

            # Single node change (M-2.1 GRU -> Transformer)
            s_text = (
                VALID_METHOD_TREE_MD.replace("method_version: v0.2", "method_version: v0.3")
                .replace("- **Selected**: GRU", "- **Selected**: Transformer")
                .replace("- **GRU** [Selected]", "- **GRU** [Superseded]")
                .replace("- **Transformer** [Candidate]", "- **Transformer** [Selected]")
            )
            write_lf(single_change, s_text)
            c1, d1 = ksks_method_diff.diff_trees(old_snap, single_change)
            self.assertEqual(c1, 0)
            self.assertEqual(d1["changed_nodes"], ["M-2.1"])
            self.assertFalse(d1["multi_variable_warning"])

            # Multi-node change (M-2.1 AND M-3.1 both changed -> multi_variable_warning: true)
            m_text = (
                s_text.replace("- **Status**: Deferred-To-Exp", "- **Status**: Confirmed")
                .replace("- **Selected**: None", "- **Selected**: VICReg")
                .replace("- **VICReg** [Candidate]", "- **VICReg** [Selected]")
            )
            write_lf(multi_change, m_text)
            c2, d2 = ksks_method_diff.diff_trees(old_snap, multi_change)
            self.assertEqual(c2, 0)
            self.assertEqual(d2["changed_nodes"], ["M-2.1", "M-3.1"])
            self.assertTrue(d2["multi_variable_warning"])


class TestValidatorAndInstaller(unittest.TestCase):
    def test_repository_validates_cleanly(self) -> None:
        ok, report = validate_skills.validate_repository(REPO_ROOT, check_sync=True)
        self.assertTrue(ok, msg=f"Repo validation failed: {report['errors']}")
        self.assertEqual(report["skill_count"], 12)
        self.assertIn("ksks-ask", report["skills"])  # type: ignore[arg-type]
        self.assertIn("ksks-mark", report["skills"])  # type: ignore[arg-type]
        self.assertIn("ksks-learn", report["skills"])  # type: ignore[arg-type]
        self.assertIn("ksks-digest", report["skills"])  # type: ignore[arg-type]
        self.assertEqual(len(report["errors"]), 0)  # type: ignore[arg-type]

    def test_validator_rejects_nested_skill_and_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_repo = Path(tmp)
            skill_dir = fake_repo / "skills" / "ksks-bad"
            bad_skill_md = """---
name: ksks-bad
description: A synthetic skill description that is long enough to satisfy the minimum length requirement for testing purposes.
allowed-tools: Bash
---

See [outside](../shared/foo.md) and [missing](references/missing.md).
"""
            write_lf(skill_dir / "SKILL.md", bad_skill_md)
            write_lf(skill_dir / "references" / "SKILL.md", "# Nested forbidden\n")

            ok, report = validate_skills.validate_repository(fake_repo, check_sync=False)
            self.assertFalse(ok)
            joined = "\n".join(report["errors"])  # type: ignore[arg-type]
            self.assertIn("Forbidden nested or misplaced SKILL.md", joined)
            self.assertIn("Forbidden non-standard frontmatter key", joined)
            self.assertIn("Contains forbidden '../'", joined)
            self.assertIn("Referenced local file 'references/missing.md' does not exist", joined)

    def test_project_and_isolated_home_installer(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            proj_dir = base / "my_research_project"
            unrelated_skill = proj_dir / ".agents" / "skills" / "custom-user-skill"
            write_lf(unrelated_skill / "SKILL.md", "# Unrelated skill\n")

            # Project copy install
            code, payload = install.install_or_uninstall(
                repo_root=REPO_ROOT,
                target="project",
                mode="copy",
                home=base / "fake_home",
                project_dir=proj_dir,
                uninstall=False,
            )
            self.assertEqual(code, 0, msg=str(payload))
            skills_root = proj_dir / ".agents" / "skills"
            for sname in sync_shared.SYNC_MANIFEST:
                self.assertTrue((skills_root / sname / "SKILL.md").is_file())

            # Uninstall removes only ksks-* and preserves custom-user-skill
            ucode, upayload = install.install_or_uninstall(
                repo_root=REPO_ROOT,
                target="project",
                mode="copy",
                home=base / "fake_home",
                project_dir=proj_dir,
                uninstall=True,
            )
            self.assertEqual(ucode, 0, msg=str(upayload))
            for sname in sync_shared.SYNC_MANIFEST:
                self.assertFalse((skills_root / sname).exists())
            self.assertTrue((unrelated_skill / "SKILL.md").is_file())

            # Doctor check on isolated home with OMP enableAgentsUser: true
            fake_home = base / "fake_home"
            (fake_home / ".agents" / "skills").mkdir(parents=True)
            write_lf(
                fake_home / ".omp" / "agent" / "config.yml",
                "enableAgentsUser: true\n",
            )
            doc = install.run_doctor(REPO_ROOT, home=fake_home)
            self.assertTrue(doc["repo_sync_ok"])
            self.assertTrue(len(doc["duplicate_warnings"]) >= 1)  # type: ignore[arg-type]

            # Optional symlink check on POSIX or permitted Windows
            if os.name != "nt":
                scode, _ = install.install_or_uninstall(
                    repo_root=REPO_ROOT,
                    target="codex",
                    mode="symlink",
                    home=fake_home,
                    uninstall=False,
                )
                self.assertEqual(scode, 0)
                self.assertTrue((fake_home / ".agents" / "skills" / "ksks-explore").is_symlink())

                # Simulate npx skills default cross-dir symlink into ~/.gemini/config/skills
                agy_skills_dir = fake_home / ".gemini" / "config" / "skills"
                agy_skills_dir.mkdir(parents=True, exist_ok=True)
                os.symlink(
                    str(fake_home / ".agents" / "skills" / "ksks-design"),
                    str(agy_skills_dir / "ksks-design"),
                    target_is_directory=True,
                )
                doc_sym = install.run_doctor(REPO_ROOT, home=fake_home)
                self.assertTrue(
                    any("uses symlinks pointing outside" in w for w in doc_sym["duplicate_warnings"]),  # type: ignore[union-attr]
                    msg=f"Expected cross-dir symlink warning, got: {doc_sym['duplicate_warnings']}",
                )


if __name__ == "__main__":
    unittest.main()
