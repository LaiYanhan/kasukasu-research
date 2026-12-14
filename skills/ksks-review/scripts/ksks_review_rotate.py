#!/usr/bin/env python3
# GENERATED FROM shared/scripts/ksks_review_rotate.py — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py
"""Rotate active research/review.md into cold research/reviews/archive/review-NNN.md."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ISSUE_HEADING_RE = re.compile(r"^##\s+(R-(\d+))\b")
STATUS_FIELD_RE = re.compile(r"^-\s+\*\*Status\*\*:\s*(.+?)\s*$")
ARCHIVE_NAME_RE = re.compile(r"^review-(\d+)\.md$")
R_TOKEN_RE = re.compile(r"^R-(\d+)$")


def parse_review_file(path: Path) -> Tuple[Optional[int], Optional[int], List[int], List[str]]:
    """Extract (review_round, frontmatter_next_id, used_issue_nums, open_issue_ids)."""
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    review_round: Optional[int] = None
    fm_next_num: Optional[int] = None
    body_start = 0

    if lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                body_start = idx + 1
                break
            raw = lines[idx].strip()
            if ":" not in raw:
                continue
            key, val = raw.split(":", 1)
            k = key.strip()
            v = val.strip().strip('"').strip("'")
            if k == "review_round" and v.isdigit():
                review_round = int(v)
            elif k == "next_issue_id":
                m = R_TOKEN_RE.fullmatch(v)
                if m:
                    fm_next_num = int(m.group(1))

    used_nums: List[int] = []
    open_issues: List[str] = []
    current_issue_id: Optional[str] = None

    for line in lines[body_start:]:
        hm = ISSUE_HEADING_RE.match(line.strip())
        if hm:
            current_issue_id = hm.group(1)
            used_nums.append(int(hm.group(2)))
            continue
        if current_issue_id is not None:
            sm = STATUS_FIELD_RE.match(line.strip())
            if sm:
                status_val = sm.group(1).strip().strip("`")
                if status_val.lower() == "open":
                    open_issues.append(current_issue_id)

    return review_round, fm_next_num, used_nums, open_issues


def scan_archive(archive_dir: Path) -> Tuple[int, int]:
    """Return (max_archived_round, max_archived_issue_num)."""
    max_round = 0
    max_issue = 0
    if not archive_dir.is_dir():
        return 0, 0

    for entry in sorted(archive_dir.iterdir()):
        if not entry.is_file():
            continue
        m = ARCHIVE_NAME_RE.match(entry.name)
        if not m:
            continue
        max_round = max(max_round, int(m.group(1)))
        r_round, fm_next, used_nums, _ = parse_review_file(entry)
        if r_round is not None:
            max_round = max(max_round, r_round)
        if used_nums:
            max_issue = max(max_issue, max(used_nums))
        if fm_next is not None and fm_next > 1:
            max_issue = max(max_issue, fm_next - 1)

    return max_round, max_issue


def rotate_review(research_dir: Path, force: bool = False) -> Tuple[int, Dict[str, object]]:
    """Inspect and rotate research/review.md if present and closed (or forced)."""
    review_path = research_dir / "review.md"
    archive_dir = research_dir / "reviews" / "archive"
    max_arch_round, max_arch_issue = scan_archive(archive_dir)

    if not review_path.is_file():
        next_round = max_arch_round + 1
        next_issue_num = max_arch_issue + 1
        return 0, {
            "ok": True,
            "rotated": False,
            "archived_path": None,
            "open_issues": [],
            "next_round": next_round,
            "next_issue_id": f"R-{next_issue_num:03d}",
        }

    fm_round, fm_next_num, used_nums, open_issues = parse_review_file(review_path)

    if open_issues and not force:
        return 2, {
            "ok": False,
            "rotated": False,
            "archived_path": None,
            "open_issues": open_issues,
            "error": (
                f"Refusing to rotate '{review_path.as_posix()}': "
                f"{len(open_issues)} issue(s) still have 'Status: Open' "
                f"({', '.join(open_issues)}). Resolve them via ksks-revise or pass --force."
            ),
        }

    current_round = fm_round if fm_round is not None else (max_arch_round + 1)
    if current_round <= max_arch_round:
        current_round = max_arch_round + 1

    archive_dir.mkdir(parents=True, exist_ok=True)
    target_archive = archive_dir / f"review-{current_round:03d}.md"
    while target_archive.exists():
        current_round += 1
        target_archive = archive_dir / f"review-{current_round:03d}.md"

    content = review_path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    with target_archive.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    review_path.unlink()

    max_used = max([max_arch_issue] + used_nums)
    next_issue_num = max_used + 1
    if fm_next_num is not None:
        next_issue_num = max(next_issue_num, fm_next_num)

    return 0, {
        "ok": True,
        "rotated": True,
        "forced": bool(open_issues and force),
        "open_issues": open_issues,
        "archived_path": target_archive.as_posix(),
        "next_round": current_round + 1,
        "next_issue_id": f"R-{next_issue_num:03d}",
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Safely rotate research/review.md into research/reviews/archive/."
    )
    parser.add_argument(
        "--research-dir",
        default="research",
        help="Path to research directory (default: research)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force rotation even if 'Status: Open' issues remain",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON summary",
    )
    args = parser.parse_args(argv)

    exit_code, payload = rotate_review(Path(args.research_dir), force=args.force)

    if args.json:
        sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    else:
        if not payload["ok"]:
            sys.stderr.write(f"[ksks_review_rotate] ERROR: {payload['error']}\n")
        elif payload["rotated"]:
            sys.stdout.write(
                f"rotated=true\n"
                f"archived_path={payload['archived_path']}\n"
                f"next_round={payload['next_round']}\n"
                f"next_issue_id={payload['next_issue_id']}\n"
            )
        else:
            sys.stdout.write(
                f"rotated=false\n"
                f"next_round={payload['next_round']}\n"
                f"next_issue_id={payload['next_issue_id']}\n"
            )

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
