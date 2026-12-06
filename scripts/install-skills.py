#!/usr/bin/env python3
"""Install A-to-Z Claude Agent Skills into supported AI coding assistants.

Created and maintained by Rajveer Jaiswal (@rajveerjaiswal900-max).

This installer copies skill folders only. It does not execute skill scripts,
install third-party dependencies, configure MCP servers, or install agent apps.
Python 3.9+; standard library only.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

REPO_URL = "https://github.com/rajveerjaiswal900-max/A-to-Z-Claude"
COLLECTION_ROOTS = {
    "public": Path("skills_export/public"),
    "examples": Path("skills_export/examples"),
    "plugins": Path("skills_export/plugins"),
    "uploaded": Path("skills_export/uploaded"),
    "ecc": Path("skills_export/ECC/skills"),
}
SOURCE_ORDER = ("public", "examples", "plugins", "uploaded", "ecc")

AGENTS = {
    "claude-code": {
        "user": Path.home() / ".claude" / "skills",
        "project": Path(".claude") / "skills",
    },
    "codex": {
        "user": Path.home() / ".agents" / "skills",
        "project": Path(".agents") / "skills",
    },
    "cursor": {
        "user": Path.home() / ".cursor" / "skills",
        "project": Path(".cursor") / "skills",
    },
    "gemini-cli": {
        "user": Path.home() / ".gemini" / "skills",
        "project": Path(".gemini") / "skills",
    },
    "github-copilot": {
        "user": Path.home() / ".copilot" / "skills",
        "project": Path(".github") / "skills",
    },
    "windsurf": {
        "user": Path.home() / ".codeium" / "windsurf" / "skills",
        "project": Path(".windsurf") / "skills",
    },
    "opencode": {
        "user": Path.home() / ".config" / "opencode" / "skills",
        "project": Path(".opencode") / "skills",
    },
}
ALIASES = {
    "claude": "claude-code",
    "gemini": "gemini-cli",
    "copilot": "github-copilot",
    "github": "github-copilot",
}
ALL_AGENTS = tuple(AGENTS.keys())
UNIVERSAL_TARGETS = {
    "user": Path.home() / ".agents" / "skills",
    "project": Path(".agents") / "skills",
}
NOTICE_NAME = "A-TO-Z-CLAUDE-DISTRIBUTION.md"
NOTICE_TEXT = """# A-to-Z Claude — Installed Collection Notice

Created and maintained by Rajveer Jaiswal (@rajveerjaiswal900-max).

These skill folders were installed from the official A-to-Z Claude distribution:
{repo_url}

A-to-Z Claude maintains this package's collection index, branding, installer,
and distribution documentation. The bundle includes material from upstream
projects and contributors. Their existing authorship notices, licenses, and
usage conditions remain applicable; this notice does not replace them.

Review each skill, its scripts, dependencies, and license before enabling it.
This installer copies files only and does not execute bundled scripts.
"""

def parse_skill_name(skill_file: Path) -> str:
    """Read a simple name field from SKILL.md YAML frontmatter."""
    try:
        text = skill_file.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    match = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", text, re.DOTALL)
    if not match:
        return ""
    for line in match.group(1).splitlines():
        field = re.match(r"^\s*name\s*:\s*(.*?)\s*$", line)
        if field:
            value = field.group(1).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                value = value[1:-1]
            return value.strip()
    return ""

def make_skill_id(value: str, folder_name: str) -> str:
    """Create a portable lowercase directory ID."""
    raw = value.strip() or folder_name
    return re.sub(r"[^a-z0-9]+", "-", raw.lower()).strip("-")[:64].strip("-")

def get_skill_candidates(repo_root: Path, selected_sources: Sequence[str]) -> List[Tuple[str, Path, str]]:
    candidates: List[Tuple[str, Path, str]] = []
    for source in SOURCE_ORDER:
        if source not in selected_sources:
            continue
        root = repo_root / COLLECTION_ROOTS[source]
        if not root.is_dir():
            print("Warning: source folder not found: {}".format(root), file=sys.stderr)
            continue
        for skill_file in sorted(root.rglob("SKILL.md")):
            if any(part.startswith(".") for part in skill_file.relative_to(root).parts):
                continue
            source_dir = skill_file.parent
            raw_name = parse_skill_name(skill_file)
            skill_id = make_skill_id(raw_name, source_dir.name)
            if not skill_id:
                print("Skipping skill with no usable name: {}".format(skill_file), file=sys.stderr)
                continue
            candidates.append((source, source_dir, skill_id))
    return candidates

def copy_skill(source_dir: Path, destination: Path, overwrite: bool) -> bool:
    if destination.exists() or destination.is_symlink():
        if not overwrite:
            return False
        if destination.is_symlink() or destination.is_file():
            destination.unlink()
        else:
            shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)

    def ignore_symlinks(current: str, names: List[str]) -> List[str]:
        base = Path(current)
        return [name for name in names if (base / name).is_symlink()]

    try:
        shutil.copytree(source_dir, destination, ignore=ignore_symlinks)
    except (OSError, shutil.Error):
        # Do not leave a partial skill directory that a later run would skip.
        if destination.exists() and not destination.is_symlink():
            shutil.rmtree(destination, ignore_errors=True)
        raise
    return True

def destination_for(agent: str, scope: str, project_dir: Path) -> Path:
    relative = UNIVERSAL_TARGETS[scope] if agent == "universal" else AGENTS[agent][scope]
    if scope != "project":
        return relative.expanduser()

    # A project checkout is untrusted input. Never follow a symlink in the
    # agent-config path: e.g. .claude -> ~/.ssh could redirect skill writes
    # outside the selected project directory.
    project_root = project_dir.resolve()
    candidate = project_root / relative
    current = project_root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(
                "Refusing project install through symlinked path component: {}".format(current)
            )

    resolved = candidate.resolve()
    if not resolved.is_relative_to(project_root):
        raise ValueError(
            "Refusing project install destination outside project directory: {}".format(resolved)
        )
    return resolved

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install A-to-Z Claude skills into Claude Code and other AI coding agents."
    )
    parser.add_argument("--agent", default="claude-code",
        help="One of: {}, universal, all. Aliases: claude, gemini, copilot.".format(", ".join(ALL_AGENTS)))
    parser.add_argument("--scope", choices=("user", "project"), default="user")
    parser.add_argument("--project-dir", type=Path, default=Path.cwd())
    parser.add_argument("--source", choices=("all",) + SOURCE_ORDER, default="all")
    parser.add_argument("--skill", action="append", default=[],
        help="Install only this skill ID; repeat this option to select multiple skills.")
    parser.add_argument("--overwrite", action="store_true",
        help="Replace existing copies. Existing skills are otherwise preserved.")
    parser.add_argument("--dry-run", action="store_true",
        help="Preview actions without copying files.")
    parser.add_argument("--list-agents", action="store_true")
    args = parser.parse_args()

    if args.list_agents:
        for agent in ALL_AGENTS:
            print("{}: user={} | project={}".format(agent, AGENTS[agent]["user"], AGENTS[agent]["project"]))
        print("universal: user={} | project={}".format(UNIVERSAL_TARGETS["user"], UNIVERSAL_TARGETS["project"]))
        print("all: install separate copies for every listed agent")
        return 0

    selected_agent = ALIASES.get(args.agent.lower(), args.agent.lower())
    if selected_agent == "all":
        selected_agents = list(ALL_AGENTS)
    elif selected_agent == "universal" or selected_agent in AGENTS:
        selected_agents = [selected_agent]
    else:
        parser.error("Unknown agent '{}'. Use --list-agents to see choices.".format(args.agent))
        return 2

    repo_root = Path(__file__).resolve().parent.parent
    sources = list(SOURCE_ORDER) if args.source == "all" else [args.source]
    candidates = get_skill_candidates(repo_root, sources)
    discovered_count = len(candidates)
    if not candidates:
        print("No skills found. Run this installer from a complete A-to-Z Claude checkout.")
        return 1

    requested = {make_skill_id(item, item) for item in args.skill}
    if requested:
        candidates = [item for item in candidates if item[2] in requested]
        found = {item[2] for item in candidates}
        missing = sorted(requested - found)
        if missing:
            print("Skill ID(s) not found: {}".format(", ".join(missing)), file=sys.stderr)
            return 1

    unique: List[Tuple[str, Path, str]] = []
    seen: Dict[str, Path] = {}
    duplicates = 0
    for item in candidates:
        source, folder, skill_id = item
        if skill_id in seen:
            duplicates += 1
            print("Duplicate ID skipped: {} ({})".format(skill_id, folder))
            continue
        seen[skill_id] = folder
        unique.append(item)

    project_dir = args.project_dir.expanduser().resolve()
    if args.scope == "project" and not args.dry_run and not project_dir.is_dir():
        print("Project directory does not exist: {}".format(project_dir), file=sys.stderr)
        return 1

    total_installed = 0
    total_skipped = 0
    total_failed = 0
    for agent in selected_agents:
        try:
            skill_root = destination_for(agent, args.scope, project_dir)
        except ValueError as exc:
            print("  Refusing unsafe install destination: {}".format(exc), file=sys.stderr)
            total_failed += 1
            continue
        print("\n{} -> {}".format(agent, skill_root))
        installed = 0
        skipped = 0
        failed = 0
        for source, folder, skill_id in unique:
            target = skill_root / skill_id
            if target.exists() and not args.overwrite:
                skipped += 1
                continue
            if args.dry_run:
                print("  [DRY RUN] {} <- {}".format(skill_id, folder.relative_to(repo_root)))
                installed += 1
                continue
            try:
                copy_skill(folder, target, args.overwrite)
                print("  Installed: {}".format(skill_id))
                installed += 1
            except (OSError, shutil.Error) as exc:
                failed += 1
                print("  Failed: {} ({})".format(skill_id, exc), file=sys.stderr)

        # Keep the notice beside the skills directory so agents that support
        # root-level Markdown skills do not mistake it for an installable skill.
        notice = skill_root.parent / NOTICE_NAME
        legacy_notice = skill_root / NOTICE_NAME
        notice_text = NOTICE_TEXT.format(repo_url=REPO_URL)
        if not args.dry_run:
            try:
                # Migrate only the exact notice generated by older installer
                # versions; preserve any file that a user has independently edited.
                if legacy_notice.is_file() and not legacy_notice.is_symlink():
                    if legacy_notice.read_text(encoding="utf-8") == notice_text:
                        notice.parent.mkdir(parents=True, exist_ok=True)
                        if notice.exists():
                            legacy_notice.unlink()
                        else:
                            legacy_notice.replace(notice)
                if not notice.exists():
                    notice.parent.mkdir(parents=True, exist_ok=True)
                    notice.write_text(notice_text, encoding="utf-8")
            except OSError as exc:
                failed += 1
                print("  Failed to write distribution notice: {}".format(exc), file=sys.stderr)
        print("  Result: {} installed, {} skipped, {} failed".format(installed, skipped, failed))
        total_installed += installed
        total_skipped += skipped
        total_failed += failed

    print("\nA-to-Z Claude installer summary")
    print("Skill folders discovered: {}".format(discovered_count))
    print("Skill folders selected: {}".format(len(candidates)))
    print("Unique skill IDs: {}".format(len(unique)))
    print("Duplicate IDs skipped during selection: {}".format(duplicates))
    print("Agent targets: {}".format(", ".join(selected_agents)))
    print("Total installed/planned: {}".format(total_installed))
    print("Total skipped (already present): {}".format(total_skipped))
    print("Total failures: {}".format(total_failed))
    print("Dry run only: no files were copied." if args.dry_run else
          "Review each installed SKILL.md and its scripts before use.")
    return 1 if total_failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
