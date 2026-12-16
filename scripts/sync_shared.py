#!/usr/bin/env python3
"""Materialize shared/ SSOT references and helper scripts into skills/ksks-*/."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent

# Explicit SSOT sync manifest (DESIGN.md Section 3 & Section 7.2.1)
SYNC_MANIFEST: Dict[str, Dict[str, List[str]]] = {
    "ksks-ask": {
        "references": ["research-protocol.md"],
        "scripts": [],
    },
    "ksks-mark": {
        "references": ["research-protocol.md", "artifact-schemas.md"],
        "scripts": [],
    },
    "ksks-learn": {
        "references": ["research-protocol.md", "artifact-schemas.md"],
        "scripts": [],
    },
    "ksks-digest": {
        "references": ["research-protocol.md", "artifact-schemas.md"],
        "scripts": [],
    },
    "ksks-explore": {
        "references": ["research-protocol.md", "artifact-schemas.md"],
        "scripts": [],
    },
    "ksks-design": {
        "references": ["research-protocol.md", "method-tree-schema.md"],
        "scripts": ["ksks_tree_lint.py"],
    },
    "ksks-refine": {
        "references": ["research-protocol.md", "method-tree-schema.md"],
        "scripts": ["ksks_tree_lint.py"],
    },
    "ksks-review": {
        "references": ["research-protocol.md", "method-tree-schema.md"],
        "scripts": ["ksks_tree_lint.py", "ksks_review_rotate.py"],
    },
    "ksks-revise": {
        "references": ["research-protocol.md", "method-tree-schema.md"],
        "scripts": ["ksks_tree_lint.py"],
    },
    "ksks-exp-init": {
        "references": [
            "research-protocol.md",
            "method-tree-schema.md",
            "artifact-schemas.md",
        ],
        "scripts": ["ksks_exp_snapshot.py"],
    },
    "ksks-exp-analyze": {
        "references": ["research-protocol.md", "method-tree-schema.md"],
        "scripts": ["ksks_tree_lint.py", "ksks_method_diff.py"],
    },
    "ksks-exp-revise": {
        "references": ["research-protocol.md", "method-tree-schema.md"],
        "scripts": ["ksks_method_diff.py", "ksks_exp_snapshot.py"],
    },
}


def render_synced_content(rel_shared_posix: str, raw_source: str) -> str:
    """Attach deterministic generated-from banner while preserving shebangs and UTF-8 LF."""
    normalized = raw_source.replace("\r\n", "\n")
    if rel_shared_posix.endswith(".md"):
        banner = (
            f"<!-- GENERATED FROM {rel_shared_posix} "
            "— DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py -->\n\n"
        )
        return banner + normalized
    if rel_shared_posix.endswith(".py"):
        banner_line = (
            f"# GENERATED FROM {rel_shared_posix} "
            "— DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py"
        )
        lines = normalized.split("\n")
        if lines and lines[0].startswith("#!"):
            return "\n".join([lines[0], banner_line] + lines[1:])
        return banner_line + "\n" + normalized
    return normalized


def sync_all(repo_root: Path = REPO_ROOT, check_only: bool = False) -> Tuple[bool, Dict[str, object]]:
    """Sync or check all manifest items across skills/ksks-*."""
    shared_dir = repo_root / "shared"
    skills_dir = repo_root / "skills"

    missing_sources: List[str] = []
    drifted: List[str] = []
    synced: List[str] = []

    for skill_name, spec in SYNC_MANIFEST.items():
        skill_root = skills_dir / skill_name
        for category in ("references", "scripts"):
            for filename in spec.get(category, []):
                src_path = shared_dir / category / filename
                rel_src = f"shared/{category}/{filename}"
                dst_path = skill_root / category / filename
                rel_dst = f"skills/{skill_name}/{category}/{filename}"

                if not src_path.is_file():
                    missing_sources.append(rel_src)
                    continue

                raw_text = src_path.read_text(encoding="utf-8")
                expected_text = render_synced_content(rel_src, raw_text)
                expected_bytes = expected_text.encode("utf-8")

                if check_only:
                    if not dst_path.is_file() or dst_path.read_bytes() != expected_bytes:
                        drifted.append(rel_dst)
                    else:
                        synced.append(rel_dst)
                else:
                    dst_path.parent.mkdir(parents=True, exist_ok=True)
                    if not dst_path.is_file() or dst_path.read_bytes() != expected_bytes:
                        with dst_path.open("w", encoding="utf-8", newline="\n") as fh:
                            fh.write(expected_text)
                        drifted.append(rel_dst)
                    if filename.endswith(".py") and os.name != "nt":
                        try:
                            dst_path.chmod(0o755)
                        except OSError:
                            pass
                    synced.append(rel_dst)

    if check_only:
        ok = len(missing_sources) == 0 and len(drifted) == 0
    else:
        ok = len(missing_sources) == 0

    return ok, {
        "ok": ok,
        "mode": "check" if check_only else "sync",
        "total_targets": len(synced) + (len(drifted) if check_only else 0),
        "updated_or_drifted": drifted,
        "missing_sources": missing_sources,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Synchronize shared/ references and helper scripts into skills/ksks-*/."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify zero drift without modifying files (exits non-zero on drift)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit JSON summary",
    )
    args = parser.parse_args(argv)

    ok, report = sync_all(REPO_ROOT, check_only=args.check)
    if args.json:
        sys.stdout.write(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    else:
        if args.check:
            if ok:
                sys.stdout.write(
                    f"[sync_shared] CHECK PASS: {report['total_targets']} synced files up to date.\n"
                )
            else:
                sys.stderr.write("[sync_shared] CHECK FAIL:\n")
                for ms in report["missing_sources"]:  # type: ignore[union-attr]
                    sys.stderr.write(f"  MISSING SOURCE: {ms}\n")
                for df in report["updated_or_drifted"]:  # type: ignore[union-attr]
                    sys.stderr.write(f"  DRIFTED/MISSING: {df}\n")
        else:
            if ok:
                updated_count = len(report["updated_or_drifted"])  # type: ignore[arg-type]
                sys.stdout.write(
                    f"[sync_shared] SYNC OK: {report['total_targets']} targets verified "
                    f"({updated_count} written/updated).\n"
                )
            else:
                sys.stderr.write("[sync_shared] SYNC FAIL: missing shared source files:\n")
                for ms in report["missing_sources"]:  # type: ignore[union-attr]
                    sys.stderr.write(f"  MISSING SOURCE: {ms}\n")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
