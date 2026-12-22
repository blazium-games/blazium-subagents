#!/usr/bin/env python3
"""Link missing host agent folders to agents/ (Claude, Cursor, Codex, Grok)."""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "agents"
TARGETS = (
    ROOT / ".claude" / "agents",
    ROOT / ".cursor" / "agents",
    ROOT / ".codex" / "agents",
    ROOT / ".agents" / "agents",
    ROOT / ".grok" / "agents",
)


def link_dir(dest: Path) -> str:
    """Populate a missing path only. Host folders often include personal agents."""
    if os.path.lexists(dest):
        return "kept"
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        dest.symlink_to(SRC, target_is_directory=True)
        return "linked"
    except OSError as exc:
        if getattr(exc, "winerror", None) != 1314:
            raise
        shutil.copytree(SRC, dest)
        return "copied"


def main() -> int:
    if not SRC.is_dir():
        print(f"missing {SRC}", file=sys.stderr)
        return 1
    for dest in TARGETS:
        action = link_dir(dest)
        print(f"{action} {dest.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
