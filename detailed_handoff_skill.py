"""Install or uninstall the detailed-handoff pointer skill.

Creates (or removes) a detailed-handoff folder next to this quick-handoff
skill folder, containing a SKILL.md that points to quick-handoff's
detailed handoff instructions. Plain files only, no symlinks.

Usage:
    python detailed_handoff_skill.py install
    python detailed_handoff_skill.py uninstall
"""

import shutil
import sys
from pathlib import Path

SKILLS_DIRECTORY = Path(__file__).resolve().parent.parent
DETAILED_HANDOFF_DIRECTORY = SKILLS_DIRECTORY / "detailed-handoff"
DETAILED_HANDOFF_SKILL_FILE = DETAILED_HANDOFF_DIRECTORY / "SKILL.md"

DETAILED_HANDOFF_SKILL_CONTENT = """---
name: detailed-handoff
description: Write a detailed handoff for the current work. Use when the user types /detailed-handoff or asks for a detailed handoff.
user-invocable: true
---

Follow the quick-handoff skill's detailed handoff instructions.
"""


def install():
    DETAILED_HANDOFF_DIRECTORY.mkdir(parents=True, exist_ok=True)
    DETAILED_HANDOFF_SKILL_FILE.write_text(DETAILED_HANDOFF_SKILL_CONTENT, encoding="utf-8")
    print(f"Installed {DETAILED_HANDOFF_SKILL_FILE}")


def uninstall():
    if DETAILED_HANDOFF_DIRECTORY.exists():
        shutil.rmtree(DETAILED_HANDOFF_DIRECTORY)
        print(f"Removed {DETAILED_HANDOFF_DIRECTORY}")
    else:
        print(f"Nothing to remove: {DETAILED_HANDOFF_DIRECTORY} does not exist")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("install", "uninstall"):
        print(__doc__)
        sys.exit(1)
    install() if sys.argv[1] == "install" else uninstall()
