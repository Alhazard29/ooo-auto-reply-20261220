"""Write a one-line out-of-office auto-reply to entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "Out until Monday: I told my manager I'm hiking in Utah and my wife "
    "I'm at a conference in Denver, so pick a lie and commit."
)


def write_entry(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    os.chmod(destination, 0o644)
    return destination


def main(argv: list[str]) -> int:
    if argv:
        print("usage: python3 main.py", file=sys.stderr)
        return 2
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(Path(configured))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
