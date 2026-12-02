#!/usr/bin/env python3
"""Refuse staged files that belong to a local-only app.

The app list lives outside the repo (see local_only_apps.py), so this check
never names a private app in tracked code or ignore rules.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from local_only_apps import local_only_apps  # noqa: E402


def is_local_only(path: Path, names: set[str]) -> bool:
    parts = path.parts
    for i, part in enumerate(parts[:-1]):
        if part == "apps" and parts[i + 1] in names:
            return True
    return False


def main(argv: list[str]) -> int:
    names = local_only_apps()
    if not names:
        return 0
    bad = [p for p in argv if is_local_only(Path(p), names)]
    if not bad:
        return 0
    print("Refusing to commit files for a local-only app:", file=sys.stderr)
    for p in bad:
        print(f"  {p}", file=sys.stderr)
    print(
        "These apps are managed outside this repo. Remove them from the commit.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
