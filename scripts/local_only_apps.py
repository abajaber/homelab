"""Local-only apps that must never be imported or reconciled.

The list lives outside the repo so private app names never appear in tracked
files, ignore rules, or commit messages. Override the path with
HOMELAB_LOCAL_ONLY_APPS.

One app name per line; blank lines and `#` comments are ignored.
"""

from __future__ import annotations

import os
from pathlib import Path

DEFAULT_PATH = Path.home() / ".config" / "homelab" / "local-only-apps"


def list_path() -> Path:
    override = os.environ.get("HOMELAB_LOCAL_ONLY_APPS")
    return Path(override).expanduser() if override else DEFAULT_PATH


def local_only_apps() -> set[str]:
    path = list_path()
    if not path.is_file():
        return set()
    return {
        line.strip()
        for line in path.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }
