#!/usr/bin/env python3
"""Cross-platform installer, uninstaller, and doctor for kasukasu-research skills."""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

import sync_shared  # noqa: E402

SKILL_NAMES: List[str] = sorted(sync_shared.SYNC_MANIFEST.keys())
ENABLE_AGENTS_USER_RE = re.compile(r"^\s*enableAgentsUser\s*:\s*true\b", re.IGNORECASE)


def remove_existing_target(path: Path) -> None:
    """Safely remove an existing skill directory or symlink across Windows and Linux."""
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.exists():
        shutil.rmtree(path)


def omp_enables_agents_user(home: Path) -> Tuple[bool, Optional[Path]]:
    """Inspect ~/.omp/agent/config.yml (or .yaml) for enableAgentsUser: true."""
    for cfg_name in ("config.yml", "config.yaml"):
        cfg_path = home / ".omp" / "agent" / cfg_name
        if not cfg_path.is_file():
            continue
        text = cfg_path.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            if ENABLE_AGENTS_USER_RE.match(line):
                return True, cfg_path
        return False, cfg_path
    return False, None


def compare_skill_tree(src_skill: Path, dst_skill: Path) -> str:
    """Compare installed skill directory against repo source skill directory."""
    if not dst_skill.exists() and not dst_skill.is_symlink():
        return "not-installed"
    is_link = dst_skill.is_symlink()
    check_dir = dst_skill
    if is_link:
        try:
            resolved = dst_skill.resolve(strict=True)
        except OSError:
            return "drifted (broken-symlink)"
        if resolved == src_skill.resolve():
            return "in-sync (symlink)"
        if not resolved.is_dir():
            return "drifted (broken-symlink)"
        check_dir = resolved

    src_files = {
        p.relative_to(src_skill).as_posix(): p
        for p in src_skill.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }
    dst_files = {
        p.relative_to(check_dir).as_posix(): p
        for p in check_dir.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }
    suffix = "symlink" if is_link else "copy"
    if set(src_files.keys()) != set(dst_files.keys()):
        return f"drifted ({suffix}-file-list-mismatch)"
    for rel, sp in src_files.items():
        if sp.read_bytes() != dst_files[rel].read_bytes():
            return f"drifted ({suffix}-content-mismatch)"
    return f"in-sync ({suffix})"


def get_global_targets_info(home: Path, antigravity_cli_dir: bool = False) -> Dict[str, Dict[str, object]]:
    """Discover global agent directories and skill roots under user's home directory."""
    codex_config_exists = (home / ".agents").is_dir() or (home / ".codex").is_dir()
    codex_skills = home / ".agents" / "skills"

    omp_base = home / ".omp"
    omp_config_exists = omp_base.is_dir()
    omp_skills = omp_base / "agent" / "skills"
    omp_shared_flag, omp_cfg_path = omp_enables_agents_user(home)

    agy_unified_base = home / ".gemini" / "config"
    agy_cli_base = home / ".gemini" / "antigravity-cli"
    gemini_base = home / ".gemini"

    if antigravity_cli_dir:
        agy_skills = agy_cli_base / "skills"
    else:
        agy_skills = agy_unified_base / "skills"
    agy_detected = agy_unified_base.is_dir() or agy_cli_base.is_dir() or gemini_base.is_dir()

    return {
        "codex": {
            "platform": "OpenAI Codex (IDE & CLI)",
            "detected": codex_config_exists,
            "skills_dir": codex_skills,
            "notes": (
                f"Detected '{(home / '.agents').as_posix()}'"
                if (home / ".agents").is_dir()
                else (
                    f"Detected '{(home / '.codex').as_posix()}'"
                    if (home / ".codex").is_dir()
                    else "Not detected (~/.agents and ~/.codex absent)"
                )
            ),
        },
        "omp": {
            "platform": "OMP / Oh My Pi CLI",
            "detected": omp_config_exists,
            "skills_dir": omp_skills,
            "omp_enable_agents_user": omp_shared_flag,
            "omp_config_path": omp_cfg_path.as_posix() if omp_cfg_path else None,
            "notes": (
                f"Detected '{omp_base.as_posix()}' "
                f"(enableAgentsUser={str(omp_shared_flag).lower()})"
                if omp_config_exists
                else "Not detected (~/.omp absent)"
            ),
        },
        "antigravity": {
            "platform": "Google Antigravity CLI (agy)",
            "detected": agy_detected,
            "skills_dir": agy_skills,
            "unified_skills_dir": agy_unified_base / "skills",
            "cli_skills_dir": agy_cli_base / "skills",
            "unified_exists": agy_unified_base.is_dir(),
            "cli_exists": agy_cli_base.is_dir(),
            "notes": (
                f"Target: '{agy_skills.as_posix()}' "
                f"(~/.gemini/config={'present' if agy_unified_base.is_dir() else 'absent'}, "
                f"~/.gemini/antigravity-cli={'present' if agy_cli_base.is_dir() else 'absent'})"
                if agy_detected
                else "Not detected (~/.gemini absent)"
            ),
        },
    }


def inspect_installed_root(skills_dir: Path, repo_root: Path) -> Dict[str, object]:
    """Inspect which ksks-* skills exist in a target skills root and their sync state."""
    installed: Dict[str, str] = {}
    if skills_dir.is_dir():
        for sname in SKILL_NAMES:
            dst = skills_dir / sname
            if dst.exists() or dst.is_symlink():
                installed[sname] = compare_skill_tree(repo_root / "skills" / sname, dst)
    return {
        "skills_dir": skills_dir.as_posix(),
        "dir_exists": skills_dir.is_dir(),
        "installed_count": len(installed),
        "installed_skills": installed,
    }


def run_doctor(
    repo_root: Path,
    home: Path,
    antigravity_cli_dir: bool = False,
) -> Dict[str, object]:
    """Gather cross-platform installation diagnostics without modifying files."""
    sync_ok, sync_report = sync_shared.sync_all(repo_root, check_only=True)
    targets = get_global_targets_info(home, antigravity_cli_dir=antigravity_cli_dir)

    inspections: Dict[str, Dict[str, object]] = {}
    for key in ("codex", "omp", "antigravity"):
        sdir = targets[key]["skills_dir"]
        assert isinstance(sdir, Path)
        info = inspect_installed_root(sdir, repo_root)
        info["platform"] = targets[key]["platform"]
        info["detected"] = targets[key]["detected"]
        info["notes"] = targets[key]["notes"]
        inspections[key] = info

    # Also inspect secondary Antigravity root so doctor shows full picture
    alt_agy_dir = (
        targets["antigravity"]["unified_skills_dir"]
        if antigravity_cli_dir
        else targets["antigravity"]["cli_skills_dir"]
    )
    assert isinstance(alt_agy_dir, Path)
    alt_agy_inspection = inspect_installed_root(alt_agy_dir, repo_root)

    duplicate_warnings: List[str] = []
    omp_shared = bool(targets["omp"]["omp_enable_agents_user"])
    codex_installed = int(inspections["codex"]["installed_count"])  # type: ignore[arg-type]
    omp_installed = int(inspections["omp"]["installed_count"])  # type: ignore[arg-type]
    if omp_shared:
        if codex_installed > 0 and omp_installed > 0:
            duplicate_warnings.append(
                "OMP config sets 'enableAgentsUser: true' while ksks-* skills are installed in "
                "BOTH '~/.agents/skills' and '~/.omp/agent/skills' (duplicate loading in OMP)."
            )
        else:
            duplicate_warnings.append(
                "OMP config sets 'enableAgentsUser: true': OMP already scans '~/.agents/skills'; "
                "avoid installing to both 'codex' and 'omp' simultaneously."
            )

    agy_primary_count = int(inspections["antigravity"]["installed_count"])  # type: ignore[arg-type]
    agy_alt_count = int(alt_agy_inspection["installed_count"])  # type: ignore[arg-type]
    if agy_primary_count > 0 and agy_alt_count > 0:
        duplicate_warnings.append(
            "ksks-* skills exist in both '~/.gemini/config/skills' and "
            "'~/.gemini/antigravity-cli/skills'; verify Antigravity CLI does not load duplicates."
        )

    # Detect cross-directory symlinks inside ~/.gemini/... (e.g. npx skills add without --copy)
    gemini_root_resolved = (home / ".gemini").resolve()
    cross_boundary_agy_roots: List[str] = []
    for agy_dir in (
        targets["antigravity"]["skills_dir"],
        alt_agy_dir,
    ):
        assert isinstance(agy_dir, Path)
        if not agy_dir.is_dir():
            continue
        for sname in SKILL_NAMES:
            candidate = agy_dir / sname
            if candidate.is_symlink():
                try:
                    resolved_target = candidate.resolve()
                    resolved_target.relative_to(gemini_root_resolved)
                except (OSError, ValueError):
                    cross_boundary_agy_roots.append(agy_dir.as_posix())
                    break
    if cross_boundary_agy_roots:
        duplicate_warnings.append(
            f"Antigravity skill root ({', '.join(cross_boundary_agy_roots)}) uses symlinks "
            "pointing outside '~/.gemini/' (e.g. '~/.agents/skills/'). Antigravity CLI ('agy') "
            "sandbox protection blocks reading symlinked subfiles across protected dot-directories. "
            "Reinstall using copy mode: 'npx skills@latest add <pkg> -g --skill \"*\" --copy -y' "
            "or 'python scripts/install.py --target antigravity --mode copy'."
        )

    return {
        "os": f"{platform.system()} {platform.release()} ({sys.platform})",
        "python_version": sys.version.split()[0],
        "python_executable": sys.executable,
        "home_dir": home.as_posix(),
        "repo_root": repo_root.as_posix(),
        "repo_skills_available": SKILL_NAMES,
        "repo_sync_ok": sync_ok,
        "repo_sync_drifted": sync_report["updated_or_drifted"],
        "targets": inspections,
        "antigravity_alternate_root": {
            "cli_dir_exists": bool(targets["antigravity"]["cli_exists"]),
            "unified_dir_exists": bool(targets["antigravity"]["unified_exists"]),
            **alt_agy_inspection,
        },
        "duplicate_warnings": duplicate_warnings,
    }


def format_doctor_report(report: Dict[str, object]) -> str:
    lines: List[str] = []
    lines.append("=== KasuKasu Research Installer Doctor ===")
    lines.append(f"Host OS          : {report['os']}")
    lines.append(f"Python Runtime   : {report['python_version']} ({report['python_executable']})")
    lines.append(f"User Home        : {report['home_dir']}")
    lines.append(f"Repository Root  : {report['repo_root']}")
    sync_label = (
        f"IN-SYNC ({len(SKILL_NAMES)} skills ready)"
        if report["repo_sync_ok"]
        else "DRIFT DETECTED"
    )
    lines.append(f"Repo SSOT Sync   : {sync_label}")
    lines.append("")
    lines.append("Detected Global Installation Targets:")

    targets: Dict[str, Dict[str, object]] = report["targets"]  # type: ignore[assignment]
    for key in ("codex", "omp", "antigravity"):
        t = targets[key]
        det = "DETECTED" if t["detected"] else "NOT DETECTED"
        lines.append(f"  [{key}] {t['platform']} — {det}")
        lines.append(f"    Skill Root : {t['skills_dir']} (exists={str(t['dir_exists']).lower()})")
        lines.append(f"    Notes      : {t['notes']}")
        inst_map: Dict[str, str] = t["installed_skills"]  # type: ignore[assignment]
        if not inst_map:
            lines.append(f"    Installed  : 0 / {len(SKILL_NAMES)} ksks-* skills")
        else:
            statuses = sorted(set(inst_map.values()))
            lines.append(
                f"    Installed  : {len(inst_map)} / {len(SKILL_NAMES)} "
                f"({', '.join(statuses)})"
            )

    alt: Dict[str, object] = report["antigravity_alternate_root"]  # type: ignore[assignment]
    lines.append(
        f"  [antigravity-alt] Secondary Antigravity Root (--antigravity-cli-dir toggle): "
        f"{alt['skills_dir']} (exists={str(alt['dir_exists']).lower()}, "
        f"installed={alt['installed_count']}/{len(SKILL_NAMES)})"
    )

    warnings: List[str] = report["duplicate_warnings"]  # type: ignore[assignment]
    lines.append("")
    if warnings:
        lines.append("Duplicate / Configuration Warnings:")
        for w in warnings:
            lines.append(f"  WARN: {w}")
    else:
        lines.append("Duplicate / Configuration Warnings: None")

    return "\n".join(lines) + "\n"


def resolve_selected_roots(
    target: str,
    home: Path,
    project_dir: Optional[Path],
    antigravity_cli_dir: bool,
    uninstall: bool,
) -> Tuple[List[Tuple[str, Path]], List[str]]:
    """Resolve list of (target_key, skills_dir) pairs and any configuration warnings."""
    warnings: List[str] = []
    targets_info = get_global_targets_info(home, antigravity_cli_dir=antigravity_cli_dir)

    if target == "project":
        base_proj = (project_dir or Path.cwd()).resolve()
        return [("project", base_proj / ".agents" / "skills")], warnings

    if target in ("codex", "omp", "antigravity"):
        sdir = targets_info[target]["skills_dir"]
        assert isinstance(sdir, Path)
        if target == "omp" and not uninstall and bool(targets_info["omp"]["omp_enable_agents_user"]):
            codex_dir = targets_info["codex"]["skills_dir"]
            assert isinstance(codex_dir, Path)
            if any((codex_dir / s).exists() for s in SKILL_NAMES):
                warnings.append(
                    "OMP 'enableAgentsUser: true' is enabled and '~/.agents/skills' already contains "
                    "ksks-* skills; installing to '~/.omp/agent/skills' may cause duplicate entries."
                )
        return [(target, sdir)], warnings

    # target == "all"
    selected: List[Tuple[str, Path]] = []
    for key in ("codex", "omp", "antigravity"):
        sdir = targets_info[key]["skills_dir"]
        assert isinstance(sdir, Path)
        if uninstall:
            if sdir.is_dir():
                selected.append((key, sdir))
        else:
            if bool(targets_info[key]["detected"]):
                if (
                    key == "omp"
                    and bool(targets_info["omp"]["omp_enable_agents_user"])
                    and bool(targets_info["codex"]["detected"])
                ):
                    warnings.append(
                        "Skipping separate '~/.omp/agent/skills' copy during '--target all' because "
                        "OMP has 'enableAgentsUser: true' and already reads '~/.agents/skills'. "
                        "Use '--target omp' explicitly to force direct installation."
                    )
                    continue
                selected.append((key, sdir))

    if uninstall:
        alt_agy = (
            targets_info["antigravity"]["unified_skills_dir"]
            if antigravity_cli_dir
            else targets_info["antigravity"]["cli_skills_dir"]
        )
        assert isinstance(alt_agy, Path)
        if alt_agy.is_dir():
            selected.append(("antigravity-alt", alt_agy))

    if not selected and not uninstall:
        warnings.append(
            "No global agent config directories (~/.agents, ~/.omp, ~/.gemini) were detected. "
            "Pass an explicit target such as '--target codex', '--target omp', or '--target antigravity'."
        )

    return selected, warnings


def install_or_uninstall(
    repo_root: Path,
    target: str,
    mode: str,
    home: Path,
    project_dir: Optional[Path] = None,
    antigravity_cli_dir: bool = False,
    uninstall: bool = False,
) -> Tuple[int, Dict[str, object]]:
    """Execute install or uninstall across resolved skill roots."""
    if not uninstall:
        sync_ok, sync_report = sync_shared.sync_all(repo_root, check_only=True)
        if not sync_ok:
            return 1, {
                "ok": False,
                "error": (
                    "Pre-install 'sync_shared.py --check' failed. "
                    "Run 'python scripts/sync_shared.py' first."
                ),
                "drifted": sync_report["updated_or_drifted"],
            }

    roots, warnings = resolve_selected_roots(
        target=target,
        home=home,
        project_dir=project_dir,
        antigravity_cli_dir=antigravity_cli_dir,
        uninstall=uninstall,
    )

    actions: List[Dict[str, object]] = []
    for label, skills_dir in roots:
        if uninstall:
            removed: List[str] = []
            if skills_dir.is_dir():
                for sname in SKILL_NAMES:
                    dst = skills_dir / sname
                    if dst.exists() or dst.is_symlink():
                        remove_existing_target(dst)
                        removed.append(sname)
            actions.append(
                {
                    "target": label,
                    "skills_dir": skills_dir.as_posix(),
                    "action": "uninstall",
                    "skills": removed,
                }
            )
        else:
            skills_dir.mkdir(parents=True, exist_ok=True)
            installed: List[str] = []
            for sname in SKILL_NAMES:
                src = repo_root / "skills" / sname
                dst = skills_dir / sname
                remove_existing_target(dst)
                if mode == "symlink":
                    try:
                        os.symlink(str(src), str(dst), target_is_directory=True)
                    except OSError as exc:
                        return 1, {
                            "ok": False,
                            "error": (
                                f"Failed to create symlink '{dst.as_posix()}' -> '{src.as_posix()}': {exc}. "
                                "On Windows without Developer Mode, use default '--mode copy'."
                            ),
                        }
                else:
                    shutil.copytree(
                        src,
                        dst,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
                    )
                installed.append(sname)
            actions.append(
                {
                    "target": label,
                    "skills_dir": skills_dir.as_posix(),
                    "action": f"install ({mode})",
                    "skills": installed,
                }
            )

    return 0, {
        "ok": True,
        "operation": "uninstall" if uninstall else "install",
        "mode": None if uninstall else mode,
        "results": actions,
        "warnings": warnings,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Cross-OS global and project installer for KasuKasu Research (ksks-*) skills."
    )
    parser.add_argument(
        "--target",
        choices=("all", "codex", "omp", "antigravity", "project"),
        default="all",
        help="Installation target (default: all detected global roots)",
    )
    parser.add_argument(
        "--mode",
        choices=("copy", "symlink"),
        default="copy",
        help="Installation mode (default: copy)",
    )
    parser.add_argument(
        "--project-dir",
        default=None,
        help="Target project directory when '--target project' is selected",
    )
    parser.add_argument(
        "--antigravity-cli-dir",
        action="store_true",
        help="Target ~/.gemini/antigravity-cli/skills instead of ~/.gemini/config/skills",
    )
    parser.add_argument(
        "--uninstall",
        action="store_true",
        help="Remove installed ksks-* skill directories from the selected target(s)",
    )
    parser.add_argument(
        "--doctor",
        action="store_true",
        help="Inspect OS, Python, detected agent targets, sync status, and duplicate warnings",
    )
    parser.add_argument(
        "--home-dir",
        default=None,
        help=argparse.SUPPRESS,
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON report",
    )
    args = parser.parse_args(argv)

    home = Path(args.home_dir).resolve() if args.home_dir else Path.home()

    if args.doctor:
        report = run_doctor(
            repo_root=REPO_ROOT,
            home=home,
            antigravity_cli_dir=args.antigravity_cli_dir,
        )
        if args.json:
            sys.stdout.write(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
        else:
            sys.stdout.write(format_doctor_report(report))
        return 0

    proj_path = Path(args.project_dir) if args.project_dir else None
    code, payload = install_or_uninstall(
        repo_root=REPO_ROOT,
        target=args.target,
        mode=args.mode,
        home=home,
        project_dir=proj_path,
        antigravity_cli_dir=args.antigravity_cli_dir,
        uninstall=args.uninstall,
    )

    if args.json:
        sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    else:
        if not payload["ok"]:
            sys.stderr.write(f"[install] ERROR: {payload['error']}\n")
        else:
            for w in payload["warnings"]:  # type: ignore[union-attr]
                sys.stdout.write(f"[install] WARN: {w}\n")
            for res in payload["results"]:  # type: ignore[union-attr]
                skills_list = res["skills"]
                sys.stdout.write(
                    f"[install] {res['action']} [{res['target']}] -> {res['skills_dir']} "
                    f"({len(skills_list)} skill(s))\n"
                )

    return code


if __name__ == "__main__":
    sys.exit(main())
