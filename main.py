"""One line: the funniest excuse for being late to work.

The excuse: a polite door-holder, a guard's 8:15 log as physical
proof, and the final-clause reversal — it was the exit, so the
courtesy accidentally evacuated the whole building. Ridiculous,
believable, and harmless enough to say to a manager.

Writes the excuse to /output/entry.txt when that directory exists,
otherwise to ./entry.txt next to the working directory.
"""

import os

ENTRY = (
    "Sorry I'm late — the guard logged me at 8:15 holding the door "
    "for everyone; it was the exit, so I let the whole building out."
)


def output_path() -> str:
    """Prefer the harness output dir; fall back to the working directory."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    return os.path.join(".", "entry.txt")


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
