"""One Line You Say to Your Alarm Clock (make.fun entry).

Writes the line to /output/entry.txt (the file the sealed scorer
reads, 1-160 UTF-8 characters) and echoes it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "Okay, five more minutes and I'll get up like a person who slept "
    "eight hours, not someone who negotiated with a pillow at 2 a.m."
)


def validate(line: str) -> str:
    """Enforce the sealed gate locally: one line, 1-160 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    print(line)


if __name__ == "__main__":
    main()
