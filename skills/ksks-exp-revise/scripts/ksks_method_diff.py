#!/usr/bin/env python3
# GENERATED FROM shared/scripts/ksks_method_diff.py — DO NOT EDIT DIRECTLY; RUN python scripts/sync_shared.py
"""Compute node-level Method Tree diff and multi-variable attribution warning."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

NODE_HEADING_RE = re.compile(r"^###\s+(M-[0-9]+(?:\.[0-9]+)*)(?:\s+(.*))?$")
TOP_SECTION_RE = re.compile(r"^##\s+(.+?)\s*$")
SUBSECTION_RE = re.compile(r"^####\s+(.+?)\s*$")
FIELD_RE = re.compile(r"^-\s+\*\*([A-Za-z][A-Za-z0-9 _/-]*)\*\*:\s*(.*)$")
CANDIDATE_RE = re.compile(r"^-\s+\*\*(.+?)\*\*\s+\[([^\]]+)\]\s*$")


def strip_wrapping(value: str) -> str:
    val = value.strip()
    if len(val) >= 2 and val.startswith("`") and val.endswith("`"):
        val = val[1:-1].strip()
    return val


def normalize_lines(lines: List[str]) -> List[str]:
    """Normalize whitespace for deterministic structural comparison."""
    return [line.strip() for line in lines if line.strip()]


def parse_tree(path: Path) -> Tuple[Optional[str], Dict[str, Dict[str, object]], List[str]]:
    """Parse method-tree.md into (method_version, ordered_nodes_dict, node_order)."""
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    lines = text.split("\n")

    method_version: Optional[str] = None
    body_start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                body_start = i + 1
                break
            if ":" in lines[i]:
                k, v = lines[i].split(":", 1)
                if k.strip() == "method_version":
                    method_version = v.strip().strip('"').strip("'")

    raw_nodes: List[Tuple[str, str, List[str]]] = []
    current_id: Optional[str] = None
    current_title = ""
    current_lines: List[str] = []
    in_fence = False

    for line in lines[body_start:]:
        if line.strip().startswith("```"):
            in_fence = not in_fence
            if current_id is not None:
                current_lines.append(line)
            continue
        if in_fence:
            if current_id is not None:
                current_lines.append(line)
            continue

        if TOP_SECTION_RE.match(line):
            if current_id is not None:
                raw_nodes.append((current_id, current_title, current_lines))
                current_id = None
                current_lines = []
            continue

        nm = NODE_HEADING_RE.match(line)
        if nm:
            if current_id is not None:
                raw_nodes.append((current_id, current_title, current_lines))
            current_id = nm.group(1).strip()
            current_title = (nm.group(2) or "").strip()
            current_lines = []
            continue

        if current_id is not None:
            current_lines.append(line)

    if current_id is not None:
        raw_nodes.append((current_id, current_title, current_lines))

    nodes: Dict[str, Dict[str, object]] = {}
    order: List[str] = []

    for nid, title, block_lines in raw_nodes:
        fields: Dict[str, str] = {}
        subsections: Dict[str, List[str]] = {}
        extra_header_lines: List[str] = []
        active_sub: Optional[str] = None

        for raw_line in block_lines:
            sm = SUBSECTION_RE.match(raw_line)
            if sm:
                active_sub = sm.group(1).strip()
                subsections.setdefault(active_sub, [])
                continue
            if active_sub is None:
                fm = FIELD_RE.match(raw_line.strip())
                if fm:
                    fields[fm.group(1).strip()] = strip_wrapping(fm.group(2))
                elif raw_line.strip():
                    extra_header_lines.append(raw_line.strip())
            else:
                subsections[active_sub].append(raw_line)

        candidates: Dict[str, Dict[str, object]] = {}
        current_cand_name: Optional[str] = None
        for raw_line in subsections.get("Candidates", []):
            if not raw_line.startswith(" ") and not raw_line.startswith("\t"):
                cm = CANDIDATE_RE.match(raw_line.strip())
                if cm:
                    cname = strip_wrapping(cm.group(1))
                    ctag = cm.group(2).strip()
                    candidates[cname] = {"tag": ctag, "details": []}
                    current_cand_name = cname
                    continue
            if current_cand_name is not None and raw_line.strip():
                details = candidates[current_cand_name]["details"]
                assert isinstance(details, list)
                details.append(raw_line.strip())

        non_evidence_subs = {
            sub_name: normalize_lines(sub_lines)
            for sub_name, sub_lines in subsections.items()
            if sub_name not in {"Candidates", "Experimental Evidence"}
        }

        nodes[nid] = {
            "id": nid,
            "title": title,
            "layer": fields.get("Layer", ""),
            "status": fields.get("Status", ""),
            "selected": fields.get("Selected", ""),
            "goal": fields.get("Goal", ""),
            "other_fields": {
                k: v
                for k, v in fields.items()
                if k not in {"Layer", "Status", "Selected", "Goal"}
            },
            "extra_header": extra_header_lines,
            "candidates": candidates,
            "subsections": non_evidence_subs,
        }
        order.append(nid)

    return method_version, nodes, order


def diff_trees(old_path: Path, new_path: Path) -> Tuple[int, Dict[str, object]]:
    """Compare two Method Tree files at the M-* node level."""
    for p in (old_path, new_path):
        if not p.is_file():
            return 1, {"ok": False, "error": f"File not found: '{p.as_posix()}'."}

    old_ver, old_nodes, old_order = parse_tree(old_path)
    new_ver, new_nodes, new_order = parse_tree(new_path)

    added_nodes: List[Dict[str, object]] = []
    removed_nodes: List[Dict[str, object]] = []
    deprecated_nodes: List[Dict[str, object]] = []
    modified_nodes: List[Dict[str, object]] = []
    changed_ids: List[str] = []

    all_ids: List[str] = []
    seen = set()
    for nid in old_order + new_order:
        if nid not in seen:
            seen.add(nid)
            all_ids.append(nid)

    for nid in all_ids:
        in_old = nid in old_nodes
        in_new = nid in new_nodes

        if not in_old and in_new:
            n_node = new_nodes[nid]
            added_nodes.append(
                {
                    "id": nid,
                    "title": n_node["title"],
                    "layer": n_node["layer"],
                    "status": n_node["status"],
                    "selected": n_node["selected"],
                }
            )
            changed_ids.append(nid)
            continue

        if in_old and not in_new:
            o_node = old_nodes[nid]
            removed_nodes.append(
                {
                    "id": nid,
                    "title": o_node["title"],
                    "old_layer": o_node["layer"],
                    "old_status": o_node["status"],
                    "old_selected": o_node["selected"],
                }
            )
            changed_ids.append(nid)
            continue

        o_node = old_nodes[nid]
        n_node = new_nodes[nid]
        if o_node["status"] != "Deprecated" and n_node["status"] == "Deprecated":
            deprecated_nodes.append(
                {
                    "id": nid,
                    "title": n_node["title"],
                    "old_status": o_node["status"],
                    "old_selected": o_node["selected"],
                }
            )
            changed_ids.append(nid)
            continue

        changes: List[str] = []
        if o_node["title"] != n_node["title"]:
            changes.append(f"- Title: {o_node['title']}\n+ Title: {n_node['title']}")
        if o_node["layer"] != n_node["layer"]:
            changes.append(f"- Layer: {o_node['layer']}\n+ Layer: {n_node['layer']}")
        if o_node["status"] != n_node["status"]:
            changes.append(f"- Status: {o_node['status']}\n+ Status: {n_node['status']}")
        if o_node["selected"] != n_node["selected"]:
            changes.append(
                f"- Selected: {o_node['selected'] or 'None'}\n"
                f"+ Selected: {n_node['selected'] or 'None'}"
            )
        if o_node["goal"] != n_node["goal"]:
            changes.append(f"- Goal: {o_node['goal']}\n+ Goal: {n_node['goal']}")

        o_cands: Dict[str, Dict[str, object]] = o_node["candidates"]  # type: ignore[assignment]
        n_cands: Dict[str, Dict[str, object]] = n_node["candidates"]  # type: ignore[assignment]
        cand_transitions: List[str] = []
        cand_names: List[str] = []
        for cname in list(o_cands.keys()) + list(n_cands.keys()):
            if cname not in cand_names:
                cand_names.append(cname)

        for cname in cand_names:
            if cname not in o_cands:
                cand_transitions.append(
                    f"+ Candidate '{cname}': [{n_cands[cname]['tag']}]"
                )
            elif cname not in n_cands:
                cand_transitions.append(
                    f"- Candidate '{cname}': [{o_cands[cname]['tag']}]"
                )
            else:
                otag = o_cands[cname]["tag"]
                ntag = n_cands[cname]["tag"]
                if otag != ntag:
                    cand_transitions.append(
                        f"~ Candidate '{cname}': [{otag}] -> [{ntag}]"
                    )
                elif (
                    ntag == "Selected"
                    and o_cands[cname]["details"] != n_cands[cname]["details"]
                ):
                    cand_transitions.append(
                        f"~ Candidate '{cname}' [Selected]: specification details updated"
                    )

        changes.extend(cand_transitions)

        o_subs: Dict[str, List[str]] = o_node["subsections"]  # type: ignore[assignment]
        n_subs: Dict[str, List[str]] = n_node["subsections"]  # type: ignore[assignment]
        all_subs = sorted(set(o_subs.keys()) | set(n_subs.keys()))
        for sub_name in all_subs:
            if o_subs.get(sub_name, []) != n_subs.get(sub_name, []):
                changes.append(f"~ Section '{sub_name}' modified")

        if (
            o_node["other_fields"] != n_node["other_fields"]
            or o_node["extra_header"] != n_node["extra_header"]
        ):
            changes.append("~ Node metadata fields modified")

        if changes:
            modified_nodes.append(
                {
                    "id": nid,
                    "title": n_node["title"],
                    "old_selected": o_node["selected"],
                    "new_selected": n_node["selected"],
                    "old_layer": o_node["layer"],
                    "new_layer": n_node["layer"],
                    "old_status": o_node["status"],
                    "new_status": n_node["status"],
                    "changes": changes,
                }
            )
            changed_ids.append(nid)

    multi_var = len(changed_ids) >= 2
    return 0, {
        "ok": True,
        "old_file": old_path.as_posix(),
        "new_file": new_path.as_posix(),
        "old_version": old_ver,
        "new_version": new_ver,
        "added_nodes": added_nodes,
        "removed_nodes": removed_nodes,
        "deprecated_nodes": deprecated_nodes,
        "modified_nodes": modified_nodes,
        "changed_nodes": changed_ids,
        "multi_variable_warning": multi_var,
    }


def format_human_diff(payload: Dict[str, object]) -> str:
    lines: List[str] = []
    lines.append(
        f"[ksks_method_diff] {payload['old_file']} ({payload['old_version']}) "
        f"-> {payload['new_file']} ({payload['new_version']})"
    )

    added: List[Dict[str, object]] = payload["added_nodes"]  # type: ignore[assignment]
    removed: List[Dict[str, object]] = payload["removed_nodes"]  # type: ignore[assignment]
    deprecated: List[Dict[str, object]] = payload["deprecated_nodes"]  # type: ignore[assignment]
    modified: List[Dict[str, object]] = payload["modified_nodes"]  # type: ignore[assignment]

    if not (added or removed or deprecated or modified):
        lines.append("  No node-level methodological changes detected.")
    else:
        for item in added:
            lines.append(
                f"\n+ ADDED {item['id']} {item['title']} "
                f"(Layer={item['layer']}, Status={item['status']}, Selected={item['selected'] or 'None'})"
            )
        for item in removed:
            lines.append(
                f"\n- REMOVED {item['id']} {item['title']} "
                f"(was Layer={item['old_layer']}, Status={item['old_status']}, Selected={item['old_selected'] or 'None'})"
            )
        for item in deprecated:
            lines.append(
                f"\n- DEPRECATED {item['id']} {item['title']} "
                f"(was Status={item['old_status']}, Selected={item['old_selected'] or 'None'})"
            )
        for item in modified:
            lines.append(f"\n~ MODIFIED {item['id']} {item['title']}")
            for ch in item["changes"]:  # type: ignore[union-attr]
                for sub_line in str(ch).splitlines():
                    lines.append(f"    {sub_line}")

    changed_list: List[str] = payload["changed_nodes"]  # type: ignore[assignment]
    mw = "true" if payload["multi_variable_warning"] else "false"
    lines.append(f"\nchanged_nodes: {json.dumps(changed_list)}")
    lines.append(f"multi_variable_warning: {mw}")
    return "\n".join(lines) + "\n"


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compute deterministic node-level diff between two Method Tree files."
    )
    parser.add_argument("old_snapshot", help="Path to parent method-snapshot.md")
    parser.add_argument("new_method_tree", help="Path to current research/method-tree.md")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON diff",
    )
    args = parser.parse_args(argv)

    code, payload = diff_trees(Path(args.old_snapshot), Path(args.new_method_tree))
    if args.json:
        sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    else:
        if not payload["ok"]:
            sys.stderr.write(f"[ksks_method_diff] ERROR: {payload['error']}\n")
        else:
            sys.stdout.write(format_human_diff(payload))
    return code


if __name__ == "__main__":
    sys.exit(main())
