"""Write the single-line worst-advice entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "'A real man fixes his plumbing,' Dad said; by noon our kitchen was "
    "a koi pond—no koi, one floating cat, and Mom pricing divorce lawyers."
)


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main():
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        if target.parent != Path("/output"):
            raise
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
