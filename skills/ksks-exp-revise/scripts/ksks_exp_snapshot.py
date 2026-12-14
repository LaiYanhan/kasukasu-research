#!/usr/bin/env python3
# GENERATED FROM shared/scripts/ksks_exp_snapshot.py — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py
"""Allocate experiments/exp-NNN, snapshot method-tree.md, and write run-meta.yaml."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

VALID_MODES = ("init", "method-revision", "bug-fix", "diagnostic", "ablation")
EXP_DIR_RE = re.compile(r"^exp-(\d+)$")


def extract_method_version(tree_path: Path) -> str:
    """Extract method_version from method-tree.md frontmatter."""
    lines = tree_path.read_text(encoding="utf-8", errors="replace").splitlines()
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                break
            if ":" in line:
                key, val = line.split(":", 1)
                if key.strip() == "method_version":
                    cleaned = val.strip().strip('"').strip("'")
                    if cleaned:
                        return cleaned
    return "unknown"


def query_git_state(cwd: Path) -> Tuple[str, bool]:
    """Return (commit_sha_or_non_git, is_dirty) gracefully without requiring git."""
    try:
        head_proc = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if head_proc.returncode != 0 or not head_proc.stdout.strip():
            return "non-git", False
        sha = head_proc.stdout.strip()

        status_proc = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        dirty = bool(status_proc.stdout.strip()) if status_proc.returncode == 0 else False
        return sha, dirty
    except (OSError, subprocess.SubprocessError):
        return "non-git", False


def parse_changed_nodes(raw: Optional[str]) -> List[str]:
    """Parse comma-separated M-* node list preserving order and uniqueness."""
    if not raw:
        return []
    seen = set()
    result: List[str] = []
    for part in raw.split(","):
        token = part.strip().strip("`")
        if not token or token.lower() == "none":
            continue
        if token not in seen:
            seen.add(token)
            result.append(token)
    return result


def yaml_quote(value: str) -> str:
    """Safely quote a string scalar in plain YAML."""
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def create_snapshot(
    mode: str,
    parent_exp: Optional[str],
    changed_nodes: List[str],
    research_dir: Path,
    exp_dir: Path,
    launch_command: str = "",
) -> Tuple[int, Dict[str, object]]:
    """Create next sequential exp-NNN directory with snapshot, run-meta.yaml, and results/."""
    tree_path = research_dir / "method-tree.md"
    if not tree_path.is_file():
        return 1, {
            "ok": False,
            "error": f"Method tree not found at '{tree_path.as_posix()}'.",
        }

    exp_dir.mkdir(parents=True, exist_ok=True)
    max_idx = 0
    for child in exp_dir.iterdir():
        if child.is_dir():
            m = EXP_DIR_RE.match(child.name)
            if m:
                max_idx = max(max_idx, int(m.group(1)))

    exp_id = f"exp-{max_idx + 1:03d}"
    run_dir = exp_dir / exp_id
    results_dir = run_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    snapshot_path = run_dir / "method-snapshot.md"
    tree_content = tree_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    with snapshot_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(tree_content)

    method_version = extract_method_version(tree_path)
    workspace_root = research_dir.resolve().parent
    git_commit, git_dirty = query_git_state(workspace_root)
    multi_var = len(changed_nodes) >= 2
    parent_val = parent_exp.strip() if parent_exp and parent_exp.strip() else "None"

    nodes_inline = "[" + ", ".join(yaml_quote(n) for n in changed_nodes) + "]"
    meta_lines = [
        f"exp_id: {exp_id}",
        f"parent_exp: {parent_val}",
        f"run_mode: {mode}",
        f"method_version: {method_version}",
        "method_snapshot: method-snapshot.md",
        f"code_git_commit: {yaml_quote(git_commit)}",
        f"code_git_dirty: {'true' if git_dirty else 'false'}",
        f"changed_nodes: {nodes_inline}",
        f"multi_variable_warning: {'true' if multi_var else 'false'}",
        f"launch_command: {yaml_quote(launch_command)}",
        "status: planned",
    ]
    run_meta_path = run_dir / "run-meta.yaml"
    with run_meta_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(meta_lines) + "\n")

    return 0, {
        "ok": True,
        "exp_id": exp_id,
        "exp_path": run_dir.as_posix(),
        "method_snapshot": snapshot_path.as_posix(),
        "run_meta": run_meta_path.as_posix(),
        "results_dir": results_dir.as_posix(),
        "parent_exp": parent_val,
        "run_mode": mode,
        "method_version": method_version,
        "code_git_commit": git_commit,
        "code_git_dirty": git_dirty,
        "changed_nodes": changed_nodes,
        "multi_variable_warning": multi_var,
        "status": "planned",
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Allocate next exp-NNN folder, snapshot method-tree.md, and write run-meta.yaml."
    )
    parser.add_argument(
        "--mode",
        required=True,
        choices=VALID_MODES,
        help="Experiment run mode",
    )
    parser.add_argument(
        "--parent",
        default=None,
        help="Parent experiment ID (e.g., exp-001)",
    )
    parser.add_argument(
        "--changed-nodes",
        default="",
        help="Comma-separated modified Method Tree node IDs (e.g., M-2.1,M-3.1)",
    )
    parser.add_argument(
        "--research-dir",
        default="research",
        help="Path to research directory (default: research)",
    )
    parser.add_argument(
        "--exp-dir",
        default="experiments",
        help="Path to experiments directory (default: experiments)",
    )
    parser.add_argument(
        "--launch-command",
        default="",
        help="Optional launch command string to record in run-meta.yaml",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON summary",
    )
    args = parser.parse_args(argv)

    changed = parse_changed_nodes(args.changed_nodes)
    code, payload = create_snapshot(
        mode=args.mode,
        parent_exp=args.parent,
        changed_nodes=changed,
        research_dir=Path(args.research_dir),
        exp_dir=Path(args.exp_dir),
        launch_command=args.launch_command,
    )

    if args.json:
        sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    else:
        if not payload["ok"]:
            sys.stderr.write(f"[ksks_exp_snapshot] ERROR: {payload['error']}\n")
        else:
            sys.stdout.write(
                f"[ksks_exp_snapshot] Created {payload['exp_id']} at {payload['exp_path']}\n"
                f"  mode: {payload['run_mode']}\n"
                f"  parent_exp: {payload['parent_exp']}\n"
                f"  method_version: {payload['method_version']}\n"
                f"  code_git_commit: {payload['code_git_commit']} (dirty={str(payload['code_git_dirty']).lower()})\n"
                f"  changed_nodes: {payload['changed_nodes']}\n"
                f"  multi_variable_warning: {str(payload['multi_variable_warning']).lower()}\n"
            )

    return code


if __name__ == "__main__":
    sys.exit(main())
