"""Best Excuse Wins.

The program writes a single excuse to /output/entry.txt: the funniest
excuse for missing a deadline, in one sentence. The blame is a laptop
that picked the worst possible minute to update; the detail that makes
it sound true is the exact clock time, 11:58 to 11:59; the sharp turn
is the deadline walking out while the machine asks how the day is
going. It also prints the line to stdout for a local run.
"""

import os
from pathlib import Path

LINE = "My laptop updated at 11:58, restarted at 11:59, and by the time it asked how my day was going, the deadline had left without me."

MAX_CHARS = 140


def validate(text: str) -> str:
    """Gate the entry: one non-blank line, 1-140 characters.

    Also enforces a UTF-8 byte-length ceiling and requires the
    deadline framing, so a line off-brief cannot pass as the entry.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if len(line.encode("utf-8")) > 400:
        raise ValueError("entry must be at most 400 UTF-8 bytes")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if "deadline" not in line:
        raise ValueError("entry must keep the missed deadline in it")
    return line


def output_path() -> Path:
    """Resolve where entry.txt goes: $OUTPUT_DIR, else /output, else ./out."""
    base = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        path = Path(base)
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return path / "entry.txt"
    except OSError:
        fallback = Path("out")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = output_path()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
