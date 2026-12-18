"""Write the excuse this entry is staking its reputation on.

The gag is small and office-true: the invite got acknowledged with a
nod, and the nod quietly promoted itself into attendance. One
sentence, sayable to a boss without rehearsing it in the mirror.
"""

import os
import sys
from pathlib import Path

# Fourteen words, well inside the twenty-word cap, with the turn
# saved for the last three.
EXCUSE = (
    "Sorry, I saw the invite, nodded at it, and somehow "
    "counted that as attending."
)

MAX_WORDS = 20
MAX_CHARS = 150


def check(line: str) -> str:
    """Refuse anything the gate or the brief would refuse."""
    if not line or line != line.strip():
        raise ValueError("the excuse must be present and trimmed")
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} characters exceeds {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("exactly one sentence, closed by its full stop")
    if "  " in line:
        raise ValueError("single spaces only, so it reads clean aloud")
    if not line[0].isupper():
        raise ValueError("a boss-facing excuse starts with a capital")
    return line


def output_path() -> Path:
    """entry.txt inside the grader's output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    line = check(EXCUSE)
    target = output_path()
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise RuntimeError("what landed on disk is not the excuse")
    print(f"wrote {len(line.split())} words, {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
