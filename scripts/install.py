#!/usr/bin/env python3
"""Install Superlearn's portable skill and optional host adapters.

Standard Agent Skill installers such as `npx skills add` need no helper: they
copy `skills/superlearn/` directly. This legacy installer also installs the
optional Codex and Kilo subagent/command adapters.

Stdlib only. `--uninstall` removes everything installed by this script.

  python3 scripts/install.py --codex
  python3 scripts/install.py --kilocode
  python3 scripts/install.py --codex --kilocode --dry-run
"""

from __future__ import annotations

import argparse
import os
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

SKILL_SRC = ROOT / "skills" / "superlearn"
CODEX_AGENT_SRC = ROOT / ".codex" / "agents" / "superlearn-researcher.toml"
KILO_COMMAND_SRC = ROOT / ".kilo" / "commands" / "superlearn.md"
KILO_AGENT_SRC = ROOT / ".kilo" / "agents" / "superlearn-researcher.md"


def plan(home: pathlib.Path, config: pathlib.Path, codex: bool, kilocode: bool):
    """Return source/destination pairs for the requested hosts."""
    pairs = []
    if codex:
        pairs.append((SKILL_SRC, home / ".agents" / "skills" / "superlearn"))
        pairs.append((CODEX_AGENT_SRC, home / ".codex" / "agents" / "superlearn-researcher.toml"))
    if kilocode:
        pairs.append((SKILL_SRC, home / ".kilo" / "skills" / "superlearn"))
        pairs.append((KILO_COMMAND_SRC, config / "kilo" / "commands" / "superlearn.md"))
        pairs.append((KILO_AGENT_SRC, config / "kilo" / "agents" / "superlearn-researcher.md"))
    return pairs


def install_path(src: pathlib.Path, dest: pathlib.Path) -> None:
    """Copy one adapter file or the complete, relocatable skill directory."""
    remove_path(dest)
    if src.is_dir():
        shutil.copytree(src, dest)
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)


def remove_path(path: pathlib.Path) -> None:
    if path.is_dir() and not path.is_symlink():
        shutil.rmtree(path)
    else:
        path.unlink(missing_ok=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--codex", action="store_true", help="install for OpenAI Codex")
    parser.add_argument(
        "--kilocode", "--kilo", action="store_true", dest="kilocode",
        help="install for Kilo (formerly Kilo Code)",
    )
    parser.add_argument(
        "--home", type=pathlib.Path, default=None,
        help="install under this directory instead of $HOME (mainly for tests)",
    )
    parser.add_argument("--dry-run", action="store_true", help="print actions, write nothing")
    parser.add_argument("--uninstall", action="store_true", help="remove installed files")
    args = parser.parse_args(argv)

    if not (args.codex or args.kilocode):
        parser.error("pick at least one of --codex / --kilocode")

    home = (args.home or pathlib.Path.home()).resolve()
    if args.home is None and os.environ.get("XDG_CONFIG_HOME"):
        config = pathlib.Path(os.environ["XDG_CONFIG_HOME"]).resolve()
    else:
        config = home / ".config"

    for src, dest in plan(home, config, args.codex, args.kilocode):
        if args.uninstall:
            print(("would remove " if args.dry_run else "removed ") + str(dest))
            if not args.dry_run:
                remove_path(dest)
            continue

        print(("would copy " if args.dry_run else "copied ") + str(dest))
        if not args.dry_run:
            install_path(src, dest)

    if not args.uninstall and not args.dry_run:
        print()
        if args.codex:
            print("Codex: invoke with `$superlearn <topic>` (or ask to learn something).")
            print("  Allow network access for research, source discovery, and localhost serving.")
        if args.kilocode:
            print("Kilo: invoke with `/superlearn <topic>` in the CLI or VS Code.")
            print("  Enable Web Search when the selected provider does not supply it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
