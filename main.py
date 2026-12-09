#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — the entry program.

The line lives in one-liner.txt: a single line of at most 200
characters in the phone's own voice — a device at 4% since noon,
watching its owner open the camera again, composing its last words
for the charger it loves. One idea, one breath, battery permitting.

This program checks the line fits and delivers it before the screen
goes dark.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 200  # the bounty's limit


def load_line(path: Path = LINE_FILE) -> str:
    """Return the phone's single line, refusing a eulogy."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; at 4%, one line is all there is power for")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: the battery cannot afford this sentence")
    if not lines[0].startswith("I"):
        raise SystemExit("the phone is not speaking: its line begins with itself")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_line()))


if __name__ == "__main__":
    main()
