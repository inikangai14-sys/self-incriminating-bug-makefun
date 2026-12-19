"""Self-Incriminating Bug Lines entry.

Writes one bug-report subject line to entry.txt in the output directory.
Standard library only; no network, no input files required.
"""

import os
from pathlib import Path

TEXT = "In 214 holiday photos, the photo app tags my thumb as family"


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    if not 1 <= len(TEXT) <= 200:
        raise ValueError("entry text must be 1 to 200 characters")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
