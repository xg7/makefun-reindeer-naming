"""Santa's backup reindeer: one-line naming entry generator.

Builds the entry for the naming contest from short fragments and
writes the finished line to /output/entry.txt.

The finished line is 107 characters, inside the 160-character limit.
"""

from pathlib import Path

ENTRY_PATH = "/output/entry.txt"


def collect_fragments():
    """Return the entry line as a tuple of short text pieces."""
    return (
        "Blitzen's understudy, ",
        "Gary: flown twice, ",
        "crashed once, still shows ",
        "up every Christmas Eve ",
        "in a hi-vis vest.",
    )


def build_entry():
    """Join the fragments into the single entry line."""
    pieces = collect_fragments()
    line = ""
    for piece in pieces:
        line += piece
    return line


def write_entry(destination=ENTRY_PATH):
    """Write the assembled entry to the destination file."""
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_entry(), encoding="utf-8")
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
