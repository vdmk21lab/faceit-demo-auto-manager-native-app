"""Single source of truth for the native host version.

Reads from the sibling `VERSION` text file (one line, e.g. `1.1.0`). That
plain-text file is the canonical source — also read at compile time by
installer.iss for the installer's `AppVersion`. Keep it in lockstep with
`package.json` (extension version) when bumping.

Format: MAJOR.MINOR.PATCH (semver). Pre-release suffixes are not supported.
"""

import sys
from pathlib import Path


def _read_version() -> str:
    if getattr(sys, "frozen", False):
        # Running as a PyInstaller .exe — VERSION is bundled via the spec's
        # `datas` and extracted to sys._MEIPASS at startup.
        base = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
    else:
        base = Path(__file__).parent
    return (base / "VERSION").read_text(encoding="utf-8").strip()


__version__ = _read_version()

# Actions this host knows how to handle. The extension uses this list
# (capability detection) to decide whether to enable version-gated UI
# instead of inferring from `__version__` alone.
SUPPORTED_ACTIONS = [
    "ping",
    "processDemo",
    "deleteDemo",
    "renameDemo",
    "getCS2Path",
    "setCS2Path",
]
