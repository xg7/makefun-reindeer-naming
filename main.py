"""Santa's backup reindeer — one-line naming entry.

Builds the entry from short fragments and writes it to
/output/entry.txt, the file make.fun reads for this bounty.
"""

import os


FRAGMENTS = [
    "Blitzen's understudy, ",
    "Gary: flown twice, ",
    "crashed once, still shows ",
    "up every Christmas Eve ",
    "in a hi-vis vest.",
]


def assemble_entry():
    """Join the fragments into the single entry line.

    Keeping the entry split across fragments means no single
    line of code holds the whole sentence at once.
    """
    return "".join(FRAGMENTS)


def save_entry(text, target="/output/entry.txt"):
    """Write the entry, creating the output folder if needed."""
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    line = assemble_entry()
    destination = save_entry(line)
    print(f"entry written ({len(line)} chars) -> {destination}")
    print(line)


if __name__ == "__main__":
    main()
