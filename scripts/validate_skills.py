#!/usr/bin/env python3
"""Strict static validator for KasuKasu Research skills and cross-agent compliance."""

from __future__ import annotations

import argparse
import json
import py_compile
import re
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

import sync_shared  # noqa: E402

EXPECTED_SKILLS: Set[str] = set(sync_shared.SYNC_MANIFEST.keys())
ALLOWED_FRONTMATTER_KEYS: Set[str] = {"name", "description", "license", "metadata"}
SKILL_NAME_RE = re.compile(r"^ksks-[a-z0-9-]+$")
MAX_SKILL_LINES = 400
MIN_DESC_LEN = 80
MAX_DESC_LEN = 350

LOCAL_REF_RE = re.compile(
    r"(?<![A-Za-z0-9_.-])((?:references|scripts)/[A-Za-z0-9_.-]+)"
)
PARENT_TRAVERSAL_RE = re.compile(r"(?:\.\./|\.\.\\)")

# Banned vendor-proprietary tool identifiers or slash-command lock-ins
BANNED_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "slash-command skill invocation lock-in ('/ksks-...')",
        re.compile(r"(?<![A-Za-z0-9_./-])/ksks-[a-z0-9-]+"),
    ),
    (
        "hardcoded MCP tool prefix ('mcp__')",
        re.compile(r"\bmcp__[A-Za-z0-9_]+"),
    ),
    (
        "vendor-specific tool identifier ('google_web_search' / 'web_search_preview')",
        re.compile(r"\b(?:google_web_search|web_search_preview|claude_desktop)\b"),
    ),
    (
        "vendor-proprietary frontmatter key ('disable-model-invocation' / 'allowed-tools')",
        re.compile(r"^(?:disable-model-invocation|allowed-tools)\s*:", re.MULTILINE),
    ),
]

TEXT_EXTENSIONS = {".md", ".py", ".yaml", ".yml", ".json", ".txt"}


def parse_strict_frontmatter(text: str, rel_path: str) -> Tuple[Dict[str, object], List[str]]:
    """Parse closed Agent Skills YAML frontmatter without external dependencies."""
    errors: List[str] = []
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, [f"{rel_path}: Missing opening '---' YAML frontmatter on line 1."]

    end_idx = -1
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx == -1:
        return {}, [f"{rel_path}: Unterminated YAML frontmatter (missing closing '---')."]

    data: Dict[str, object] = {}
    current_map_key: Optional[str] = None

    for lno in range(1, end_idx):
        raw = lines[lno]
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        if "\t" in raw[:indent + 1]:
            errors.append(f"{rel_path}:{lno + 1}: Tabs are not allowed in YAML frontmatter.")
            continue

        if indent == 0:
            current_map_key = None
            if ":" not in raw:
                errors.append(f"{rel_path}:{lno + 1}: Invalid frontmatter entry '{raw}'.")
                continue
            key, val = raw.split(":", 1)
            key = key.strip()
            val_str = val.strip()
            if key in data:
                errors.append(f"{rel_path}:{lno + 1}: Duplicate frontmatter key '{key}'.")
            if val_str == "":
                data[key] = {}
                current_map_key = key
            else:
                data[key] = val_str.strip('"').strip("'")
        else:
            if current_map_key is None or not isinstance(data.get(current_map_key), dict):
                errors.append(
                    f"{rel_path}:{lno + 1}: Unexpected indented line outside mapping block."
                )
                continue
            stripped = raw.strip()
            if ":" not in stripped:
                errors.append(
                    f"{rel_path}:{lno + 1}: Invalid nested mapping line '{stripped}'."
                )
                continue
            sub_k, sub_v = stripped.split(":", 1)
            sub_dict = data[current_map_key]
            assert isinstance(sub_dict, dict)
            sub_dict[sub_k.strip()] = sub_v.strip().strip('"').strip("'")

    return data, errors


def check_encoding_and_eol(file_path: Path, repo_root: Path) -> List[str]:
    """Verify UTF-8 without BOM and strict LF line endings."""
    rel = file_path.relative_to(repo_root).as_posix()
    errors: List[str] = []
    raw = file_path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{rel}: Contains UTF-8 BOM (must be UTF-8 without BOM).")
    if b"\r\n" in raw or b"\r" in raw:
        errors.append(f"{rel}: Contains CR/CRLF line endings (must be LF '\\n').")
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"{rel}: Invalid UTF-8 encoding ({exc}).")
    return errors


def validate_repository(
    repo_root: Path = REPO_ROOT,
    check_sync: bool = True,
) -> Tuple[bool, Dict[str, object]]:
    """Execute full static validation across skills, shared files, and scripts."""
    errors: List[str] = []
    warnings: List[str] = []

    skills_root = repo_root / "skills"
    if not skills_root.is_dir():
        return False, {
            "ok": False,
            "skill_count": 0,
            "errors": [f"Missing skills directory: '{skills_root.as_posix()}'."],
            "warnings": [],
        }

    # 1. Flat 1-level skill directory structure & zero nested SKILL.md
    discovered_skills: List[Path] = []
    for entry in sorted(skills_root.iterdir()):
        if entry.name.startswith("."):
            continue
        if not entry.is_dir():
            errors.append(
                f"skills/{entry.name}: Unexpected non-directory entry inside 'skills/'."
            )
            continue
        discovered_skills.append(entry)

    discovered_names = {d.name for d in discovered_skills}
    if repo_root == REPO_ROOT:
        missing_expected = sorted(EXPECTED_SKILLS - discovered_names)
        extra_unexpected = sorted(discovered_names - EXPECTED_SKILLS)
        if missing_expected:
            errors.append(f"Missing expected ksks-* skill directories: {missing_expected}.")
        if extra_unexpected:
            errors.append(f"Unexpected skill directories outside manifest: {extra_unexpected}.")

    # Scan for nested SKILL.md anywhere under skills/ and shared/
    for scan_base in (skills_root, repo_root / "shared"):
        if not scan_base.is_dir():
            continue
        for p in scan_base.rglob("*"):
            if p.is_file() and p.name.lower() == "skill.md":
                rel_parts = p.relative_to(repo_root).parts
                is_valid_top_skill = (
                    len(rel_parts) == 3
                    and rel_parts[0] == "skills"
                    and rel_parts[2] == "SKILL.md"
                )
                if not is_valid_top_skill:
                    errors.append(
                        f"{p.relative_to(repo_root).as_posix()}: "
                        "Forbidden nested or misplaced SKILL.md file."
                    )

    # 2 & 3 & 4 & 6. Validate each skill directory
    for skill_dir in discovered_skills:
        skill_name = skill_dir.name
        skill_md = skill_dir / "SKILL.md"
        rel_skill_md = skill_md.relative_to(repo_root).as_posix()

        if not SKILL_NAME_RE.fullmatch(skill_name):
            errors.append(
                f"skills/{skill_name}: Directory name must match '^ksks-[a-z0-9-]+$'."
            )

        if not skill_md.is_file():
            errors.append(f"skills/{skill_name}: Missing required SKILL.md.")
            continue

        enc_errors = check_encoding_and_eol(skill_md, repo_root)
        errors.extend(enc_errors)
        if enc_errors:
            continue

        content = skill_md.read_text(encoding="utf-8")
        lines = content.splitlines()
        if len(lines) > MAX_SKILL_LINES:
            errors.append(
                f"{rel_skill_md}: Exceeds maximum {MAX_SKILL_LINES} lines ({len(lines)} lines)."
            )

        fm, fm_errors = parse_strict_frontmatter(content, rel_skill_md)
        errors.extend(fm_errors)

        unknown_keys = sorted(set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS)
        if unknown_keys:
            errors.append(
                f"{rel_skill_md}: Forbidden non-standard frontmatter key(s): {unknown_keys} "
                f"(allowed: {sorted(ALLOWED_FRONTMATTER_KEYS)})."
            )

        fm_name = fm.get("name")
        if not isinstance(fm_name, str) or not fm_name:
            errors.append(f"{rel_skill_md}: Frontmatter missing required string 'name'.")
        else:
            if fm_name != skill_name:
                errors.append(
                    f"{rel_skill_md}: Frontmatter name '{fm_name}' does not match "
                    f"directory name '{skill_name}'."
                )
            if not SKILL_NAME_RE.fullmatch(fm_name):
                errors.append(
                    f"{rel_skill_md}: Frontmatter name '{fm_name}' must match '^ksks-[a-z0-9-]+$'."
                )

        fm_desc = fm.get("description")
        if not isinstance(fm_desc, str) or not fm_desc:
            errors.append(f"{rel_skill_md}: Frontmatter missing required string 'description'.")
        else:
            desc_len = len(fm_desc)
            if desc_len < MIN_DESC_LEN or desc_len > MAX_DESC_LEN:
                errors.append(
                    f"{rel_skill_md}: Frontmatter 'description' length is {desc_len} chars "
                    f"(must be {MIN_DESC_LEN}–{MAX_DESC_LEN} chars)."
                )

        # Check no ../ traversal in SKILL.md
        if PARENT_TRAVERSAL_RE.search(content):
            errors.append(
                f"{rel_skill_md}: Contains forbidden '../' parent path traversal; "
                "skills must be strictly self-contained."
            )

        # Check every referenced references/* and scripts/* exists locally
        for match in LOCAL_REF_RE.finditer(content):
            rel_ref = match.group(1).rstrip(".,;:)")
            if "*" in rel_ref or "<" in rel_ref:
                continue
            target_file = skill_dir / rel_ref
            if not target_file.is_file():
                errors.append(
                    f"{rel_skill_md}: Referenced local file '{rel_ref}' does not exist "
                    f"inside 'skills/{skill_name}/'."
                )

        # Check banned vendor lock-in patterns across all markdown files in skill
        for md_file in skill_dir.rglob("*.md"):
            rel_md = md_file.relative_to(repo_root).as_posix()
            md_text = md_file.read_text(encoding="utf-8", errors="replace")
            for label, pattern in BANNED_PATTERNS:
                m = pattern.search(md_text)
                if m:
                    errors.append(
                        f"{rel_md}: Contains banned {label}: '{m.group(0)}'."
                    )

    # 4. Validate UTF-8 LF across all repo text files and py_compile all .py files
    scan_targets: List[Path] = []
    for root_file in (".gitattributes", ".gitignore", "LICENSE", "DESIGN.md"):
        candidate = repo_root / root_file
        if candidate.is_file():
            scan_targets.append(candidate)
    for readme_file in sorted(repo_root.glob("README*.md")):
        if readme_file.is_file():
            scan_targets.append(readme_file)

    for folder_name in ("shared", "scripts", "skills", "tests"):
        folder = repo_root / folder_name
        if not folder.is_dir():
            continue
        for p in sorted(folder.rglob("*")):
            if "__pycache__" in p.parts:
                continue
            if p.is_file() and (p.suffix in TEXT_EXTENSIONS or p.name == ".gitattributes"):
                scan_targets.append(p)

    with tempfile.TemporaryDirectory() as tmp_pyc_dir:
        for file_path in scan_targets:
            errors.extend(check_encoding_and_eol(file_path, repo_root))
            if file_path.suffix == ".py":
                rel_py = file_path.relative_to(repo_root).as_posix()
                first_line = (
                    file_path.read_text(encoding="utf-8", errors="replace").splitlines() or [""]
                )[0]
                if not rel_py.startswith("tests/") and first_line != "#!/usr/bin/env python3":
                    errors.append(
                        f"{rel_py}: Must start with '#!/usr/bin/env python3'."
                    )
                pyc_out = Path(tmp_pyc_dir) / (file_path.stem + ".pyc")
                try:
                    py_compile.compile(str(file_path), cfile=str(pyc_out), doraise=True)
                except py_compile.PyCompileError as exc:
                    errors.append(f"{rel_py}: Python compilation failed: {exc.msg}")

    # 5. Assert zero sync drift
    if check_sync and (repo_root / "shared").is_dir():
        sync_ok, sync_report = sync_shared.sync_all(repo_root, check_only=True)
        if not sync_ok:
            for ms in sync_report["missing_sources"]:  # type: ignore[union-attr]
                errors.append(f"sync_shared: Missing source '{ms}'.")
            for df in sync_report["updated_or_drifted"]:  # type: ignore[union-attr]
                errors.append(
                    f"sync_shared: '{df}' is missing or drifted from shared/ SSOT."
                )

    # Deduplicate while preserving order
    dedup_errors: List[str] = []
    seen_err: Set[str] = set()
    for err in errors:
        if err not in seen_err:
            seen_err.add(err)
            dedup_errors.append(err)

    ok = len(dedup_errors) == 0
    return ok, {
        "ok": ok,
        "skill_count": len(discovered_skills),
        "skills": sorted(discovered_names),
        "checked_files": len(scan_targets),
        "errors": dedup_errors,
        "warnings": warnings,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate all skills/ksks-* against Agent Skills spec and repo invariants."
    )
    parser.add_argument(
        "--repo-root",
        default=str(REPO_ROOT),
        help="Repository root directory to validate",
    )
    parser.add_argument(
        "--skip-sync-check",
        action="store_true",
        help="Skip sync_shared.py --check (useful for isolated synthetic fixtures)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON validation report",
    )
    args = parser.parse_args(argv)

    target_root = Path(args.repo_root).resolve()
    ok, report = validate_repository(target_root, check_sync=not args.skip_sync_check)

    if args.json:
        sys.stdout.write(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    else:
        status = "PASS" if ok else "FAIL"
        sys.stdout.write(
            f"[validate_skills] {status}: {report['skill_count']} skill(s), "
            f"{report['checked_files']} file(s) checked, "
            f"{len(report['errors'])} error(s), {len(report['warnings'])} warning(s).\n"
        )
        for w in report["warnings"]:  # type: ignore[union-attr]
            sys.stdout.write(f"  WARN: {w}\n")
        for e in report["errors"]:  # type: ignore[union-attr]
            sys.stderr.write(f"  ERROR: {e}\n")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
