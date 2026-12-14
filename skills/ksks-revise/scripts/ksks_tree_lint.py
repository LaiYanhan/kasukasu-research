#!/usr/bin/env python3
# GENERATED FROM shared/scripts/ksks_tree_lint.py — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py
"""Deterministic structural and citation linter for research/method-tree.md."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

VALID_LAYERS = {"L0", "L1", "L2", "L3", "L4"}
VALID_STATUSES = {
    "Draft",
    "Confirmed",
    "Deferred-To-Exp",
    "Needs-Revision",
    "Deprecated",
}
VALID_CANDIDATE_TAGS = {
    "Proposed",
    "Selected",
    "Candidate",
    "Rejected",
    "Superseded",
}
VALID_VERIFICATION_TIERS = {
    "Verified-FullText",
    "Verified-Abstract",
    "Verified-Metadata",
    "Unverified-Memory",
}
EMPTY_VALUES = {"", "none", "n/a", "na", "tbd", "-"}

NODE_HEADING_RE = re.compile(r"^###\s+(\S+)(?:\s+(.*))?$")
NODE_ID_RE = re.compile(r"^M-[0-9]+(?:\.[0-9]+)*$")
FIELD_RE = re.compile(r"^-\s+\*\*([A-Za-z][A-Za-z0-9 _/-]*)\*\*:\s*(.*)$")
SUBSECTION_RE = re.compile(r"^####\s+(.+?)\s*$")
TOP_SECTION_RE = re.compile(r"^##\s+(.+?)\s*$")
CANDIDATE_RE = re.compile(r"^-\s+\*\*(.+?)\*\*\s+\[([^\]]+)\]\s*$")
PAPER_ID_RE = re.compile(r"\b(P[0-9]{3,})\b")
EXP_ID_RE = re.compile(r"\bexp-[0-9]{3,}\b")
M_REF_RE = re.compile(r"\b(M-[A-Za-z0-9._-]+)\b")


def strip_wrapping(value: str) -> str:
    """Strip surrounding whitespace and single pair of backticks."""
    val = value.strip()
    if len(val) >= 2 and val.startswith("`") and val.endswith("`"):
        val = val[1:-1].strip()
    return val


def parse_frontmatter(lines: List[str]) -> Tuple[Dict[str, str], int, List[str]]:
    """Parse leading YAML-like frontmatter block."""
    errors: List[str] = []
    idx = 0
    while idx < len(lines) and lines[idx].strip().startswith("<!--"):
        idx += 1
    if idx >= len(lines) or lines[idx].strip() != "---":
        return {}, 0, ["Missing YAML frontmatter delimiter '---' at top of file."]

    end_idx = -1
    for i in range(idx + 1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx == -1:
        return {}, 0, ["Unterminated YAML frontmatter (missing closing '---')."]

    meta: Dict[str, str] = {}
    for line_no in range(idx + 1, end_idx):
        raw = lines[line_no].strip()
        if not raw or raw.startswith("#"):
            continue
        if ":" not in raw:
            errors.append(f"Line {line_no + 1}: Malformed frontmatter line '{raw}'.")
            continue
        key, val = raw.split(":", 1)
        meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta, end_idx + 1, errors


def parse_literature_index(lit_path: Path) -> Tuple[Dict[str, str], List[str]]:
    """Return mapping {Pxxx: verification_tier} from research/literature/index.md."""
    errors: List[str] = []
    tiers: Dict[str, str] = {}
    try:
        raw_bytes = lit_path.read_bytes()
    except OSError as exc:
        return {}, [f"Cannot read literature index '{lit_path.as_posix()}': {exc}"]

    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        errors.append(f"Literature index '{lit_path.as_posix()}' contains UTF-8 BOM.")
    text = raw_bytes.decode("utf-8", errors="replace")

    for line_no, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 5:
            continue
        first = strip_wrapping(cells[0])
        if not PAPER_ID_RE.fullmatch(first):
            continue
        tier = strip_wrapping(cells[4])
        if tier not in VALID_VERIFICATION_TIERS:
            errors.append(
                f"Literature index line {line_no}: Paper '{first}' has invalid "
                f"Verification Tier '{tier}'."
            )
        tiers[first] = tier
    return tiers, errors


def lint_method_tree(
    tree_path: Path,
    literature_path: Optional[Path] = None,
    explicit_literature: bool = False,
) -> Dict[str, object]:
    """Run deterministic structural and citation checks on method-tree.md."""
    errors: List[str] = []
    warnings: List[str] = []

    if not tree_path.is_file():
        return {
            "ok": False,
            "file": tree_path.as_posix(),
            "method_version": None,
            "node_count": 0,
            "errors": [f"File not found: '{tree_path.as_posix()}'."],
            "warnings": [],
        }

    raw_bytes = tree_path.read_bytes()
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        errors.append("File contains a UTF-8 BOM; must be UTF-8 without BOM.")
    if b"\r\n" in raw_bytes:
        errors.append("File contains CRLF line endings; must use LF ('\\n').")

    try:
        text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        return {
            "ok": False,
            "file": tree_path.as_posix(),
            "method_version": None,
            "node_count": 0,
            "errors": [f"Invalid UTF-8 encoding: {exc}"],
            "warnings": [],
        }

    lines = text.split("\n")
    frontmatter, body_start, fm_errors = parse_frontmatter(lines)
    errors.extend(fm_errors)

    method_version = frontmatter.get("method_version", "")
    if not method_version:
        errors.append("Frontmatter missing required non-empty 'method_version'.")
    for recommended_key in ("last_updated", "last_updated_by", "goal_ref"):
        if not frontmatter.get(recommended_key):
            warnings.append(f"Frontmatter missing recommended key '{recommended_key}'.")

    # Resolve literature index if present or explicitly provided
    lit_tiers: Optional[Dict[str, str]] = None
    resolved_lit: Optional[Path] = None
    if literature_path is not None:
        resolved_lit = literature_path
        if not resolved_lit.is_file():
            if explicit_literature:
                errors.append(
                    f"Specified literature index not found: '{resolved_lit.as_posix()}'."
                )
            else:
                resolved_lit = None
    else:
        auto_lit = tree_path.parent / "literature" / "index.md"
        if auto_lit.is_file():
            resolved_lit = auto_lit

    if resolved_lit is not None and resolved_lit.is_file():
        lit_tiers, lit_errors = parse_literature_index(resolved_lit)
        errors.extend(lit_errors)

    # Scan sections and collect M-* node blocks
    nodes: List[Dict[str, object]] = []
    has_graveyard = False
    current_node: Optional[Dict[str, object]] = None
    in_code_fence = False

    for idx in range(body_start, len(lines)):
        line = lines[idx]
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_fence = not in_code_fence
            if current_node is not None:
                cast_lines = current_node["lines"]
                assert isinstance(cast_lines, list)
                cast_lines.append((idx + 1, line))
            continue
        if in_code_fence:
            if current_node is not None:
                cast_lines = current_node["lines"]
                assert isinstance(cast_lines, list)
                cast_lines.append((idx + 1, line))
            continue

        top_match = TOP_SECTION_RE.match(line)
        if top_match:
            current_node = None
            heading_title = top_match.group(1).strip()
            if "Dead-Ends & Rejected Decisions (Graveyard)" in heading_title:
                has_graveyard = True
            continue

        node_match = NODE_HEADING_RE.match(line)
        if node_match:
            token = node_match.group(1).strip()
            title = (node_match.group(2) or "").strip()
            if token.startswith("M-"):
                current_node = {
                    "id": token,
                    "title": title,
                    "line": idx + 1,
                    "lines": [],
                }
                nodes.append(current_node)
                continue

        if current_node is not None:
            cast_lines = current_node["lines"]
            assert isinstance(cast_lines, list)
            cast_lines.append((idx + 1, line))

    if not nodes:
        errors.append("No '### M-<id>' node blocks found in method-tree.md.")

    if not has_graveyard:
        warnings.append(
            "Missing '## Dead-Ends & Rejected Decisions (Graveyard)' section at bottom."
        )

    seen_ids: Set[str] = set()
    all_valid_ids: Set[str] = set()
    for node in nodes:
        node_id = str(node["id"])
        line_no = int(node["line"])
        if not NODE_ID_RE.fullmatch(node_id):
            errors.append(
                f"Line {line_no}: Invalid node ID '{node_id}' "
                "(expected 'M-<digits>' or 'M-<digits>.<digits>')."
            )
        elif node_id in seen_ids:
            errors.append(f"Line {line_no}: Duplicate node ID '{node_id}'.")
        else:
            seen_ids.add(node_id)
            all_valid_ids.add(node_id)

    cross_dep_checks: List[Tuple[str, int, str]] = []

    for node in nodes:
        node_id = str(node["id"])
        node_line = int(node["line"])
        node_title = str(node["title"])
        if not node_title:
            warnings.append(f"Node {node_id} (line {node_line}): Missing node title.")

        node_lines: List[Tuple[int, str]] = node["lines"]  # type: ignore[assignment]
        fields: Dict[str, str] = {}
        subsections: Dict[str, List[Tuple[int, str]]] = {}
        active_sub: Optional[str] = None

        for lno, raw_line in node_lines:
            sub_m = SUBSECTION_RE.match(raw_line)
            if sub_m:
                active_sub = sub_m.group(1).strip()
                subsections.setdefault(active_sub, [])
                continue
            if active_sub is None:
                fm = FIELD_RE.match(raw_line.strip())
                if fm:
                    fields[fm.group(1).strip()] = fm.group(2).strip()
            else:
                subsections[active_sub].append((lno, raw_line))

        layer = strip_wrapping(fields.get("Layer", ""))
        if layer not in VALID_LAYERS:
            errors.append(
                f"Node {node_id} (line {node_line}): Invalid or missing Layer "
                f"'{layer}' (expected one of {sorted(VALID_LAYERS)})."
            )

        status = strip_wrapping(fields.get("Status", ""))
        if status not in VALID_STATUSES:
            errors.append(
                f"Node {node_id} (line {node_line}): Invalid or missing Status "
                f"'{status}' (expected one of {sorted(VALID_STATUSES)})."
            )

        selected_field = strip_wrapping(fields.get("Selected", ""))
        selected_is_empty = selected_field.lower() in EMPTY_VALUES

        # Parse candidates
        cand_lines = subsections.get("Candidates", [])
        candidates: List[Dict[str, object]] = []
        current_cand: Optional[Dict[str, object]] = None
        for lno, raw_line in cand_lines:
            if not raw_line.startswith(" ") and not raw_line.startswith("\t"):
                cm = CANDIDATE_RE.match(raw_line.strip())
                if cm:
                    cand_name = strip_wrapping(cm.group(1))
                    cand_tag = cm.group(2).strip()
                    if cand_tag not in VALID_CANDIDATE_TAGS:
                        errors.append(
                            f"Node {node_id} (line {lno}): Candidate '{cand_name}' has "
                            f"invalid tag '[{cand_tag}]'."
                        )
                    current_cand = {
                        "name": cand_name,
                        "tag": cand_tag,
                        "line": lno,
                        "sublines": [],
                    }
                    candidates.append(current_cand)
                    continue
                if raw_line.strip().startswith("- "):
                    errors.append(
                        f"Node {node_id} (line {lno}): Malformed candidate entry "
                        f"'{raw_line.strip()}' (expected '- **<Name>** [<Tag>]')."
                    )
                    current_cand = None
                    continue
            if current_cand is not None and raw_line.strip():
                sub_list = current_cand["sublines"]
                assert isinstance(sub_list, list)
                sub_list.append((lno, raw_line.strip()))

        selected_cands = [c for c in candidates if c["tag"] == "Selected"]
        if len(selected_cands) > 1:
            errors.append(
                f"Node {node_id} (line {node_line}): Multiple '[Selected]' candidates "
                f"found ({[c['name'] for c in selected_cands]})."
            )

        if status == "Confirmed":
            if selected_is_empty:
                errors.append(
                    f"Node {node_id} (line {node_line}): Status is 'Confirmed' but "
                    "'- **Selected**:' field is empty/None."
                )
            if len(selected_cands) == 0:
                errors.append(
                    f"Node {node_id} (line {node_line}): Status is 'Confirmed' but "
                    "no candidate is tagged '[Selected]'."
                )
            elif len(selected_cands) == 1:
                cand_name = str(selected_cands[0]["name"])
                if not selected_is_empty and cand_name != selected_field:
                    errors.append(
                        f"Node {node_id} (line {node_line}): '- **Selected**: {selected_field}' "
                        f"does not match '[Selected]' candidate '{cand_name}'."
                    )
        elif status in {"Draft", "Deprecated"} and len(selected_cands) > 0:
            errors.append(
                f"Node {node_id} (line {node_line}): Status is '{status}' "
                "but a candidate is tagged '[Selected]'."
            )

        # Verify evidence on [Selected] candidates
        for sc in selected_cands:
            sc_name = str(sc["name"])
            sc_line = int(sc["line"])
            sc_sublines: List[Tuple[int, str]] = sc["sublines"]  # type: ignore[assignment]
            joined = "\n".join(text_line for _, text_line in sc_sublines)
            paper_ids = PAPER_ID_RE.findall(joined)
            has_exp_evidence = bool(EXP_ID_RE.search(joined))

            inline_tiers = [t for t in VALID_VERIFICATION_TIERS if t in joined]
            has_inline_verified = any(
                t in {"Verified-FullText", "Verified-Abstract", "Verified-Metadata"}
                for t in inline_tiers
            )
            has_unverified_marker = (
                "Unverified-Memory" in joined or "[UNVERIFIED]" in joined.upper()
            )

            if lit_tiers is not None and paper_ids:
                resolved_tiers: List[str] = []
                for pid in paper_ids:
                    if pid not in lit_tiers:
                        errors.append(
                            f"Node {node_id} (line {sc_line}): '[Selected]' candidate "
                            f"'{sc_name}' cites '{pid}', which is missing from "
                            f"'{resolved_lit.as_posix() if resolved_lit else 'literature/index.md'}'."
                        )
                    else:
                        resolved_tiers.append(lit_tiers[pid])
                if resolved_tiers and all(
                    t == "Unverified-Memory" for t in resolved_tiers
                ) and not has_exp_evidence:
                    errors.append(
                        f"Node {node_id} (line {sc_line}): '[Selected]' candidate "
                        f"'{sc_name}' relies solely on 'Unverified-Memory' citations "
                        f"({sorted(set(paper_ids))})."
                    )
            elif has_unverified_marker and not has_inline_verified and not has_exp_evidence:
                errors.append(
                    f"Node {node_id} (line {sc_line}): '[Selected]' candidate "
                    f"'{sc_name}' relies solely on 'Unverified-Memory' / '[UNVERIFIED]' evidence."
                )

        # Verify Deferred-To-Exp criteria
        if status == "Deferred-To-Exp":
            crit_lines = subsections.get("Deferred Experimental Criteria", [])
            meaningful_crit = []
            for _, raw_line in crit_lines:
                cleaned = raw_line.strip().lstrip("-*").strip()
                if cleaned and cleaned.lower() not in EMPTY_VALUES and not cleaned.lower().startswith("n/a "):
                    meaningful_crit.append(cleaned)
            if not meaningful_crit:
                errors.append(
                    f"Node {node_id} (line {node_line}): Status is 'Deferred-To-Exp' "
                    "but '#### Deferred Experimental Criteria' is empty or N/A."
                )

        # Collect Cross-Dependencies references
        dep_lines = subsections.get("Cross-Dependencies", [])
        for lno, raw_line in dep_lines:
            for ref_token in M_REF_RE.findall(raw_line):
                cross_dep_checks.append((node_id, lno, ref_token))

    for src_id, lno, ref_token in cross_dep_checks:
        if not NODE_ID_RE.fullmatch(ref_token):
            errors.append(
                f"Node {src_id} (line {lno}): Malformed Cross-Dependency ID '{ref_token}'."
            )
        elif ref_token == src_id:
            errors.append(
                f"Node {src_id} (line {lno}): Self-referential Cross-Dependency '{ref_token}'."
            )
        elif ref_token not in all_valid_ids:
            errors.append(
                f"Node {src_id} (line {lno}): Cross-Dependency '{ref_token}' does not exist."
            )

    return {
        "ok": len(errors) == 0,
        "file": tree_path.as_posix(),
        "method_version": method_version or None,
        "node_count": len(nodes),
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate research/method-tree.md structure, FSM rules, and citations."
    )
    parser.add_argument("method_tree", help="Path to research/method-tree.md")
    parser.add_argument(
        "--literature",
        default=None,
        help="Optional path to research/literature/index.md",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON report",
    )
    args = parser.parse_args(argv)

    tree_path = Path(args.method_tree)
    lit_path = Path(args.literature) if args.literature else None
    result = lint_method_tree(
        tree_path=tree_path,
        literature_path=lit_path,
        explicit_literature=args.literature is not None,
    )

    if args.json:
        sys.stdout.write(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    else:
        status_label = "PASS" if result["ok"] else "FAIL"
        sys.stdout.write(
            f"[ksks_tree_lint] {status_label}: {result['file']} "
            f"(version={result['method_version']}, nodes={result['node_count']})\n"
        )
        for warning in result["warnings"]:  # type: ignore[union-attr]
            sys.stdout.write(f"  WARN: {warning}\n")
        for err in result["errors"]:  # type: ignore[union-attr]
            sys.stdout.write(f"  ERROR: {err}\n")

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
