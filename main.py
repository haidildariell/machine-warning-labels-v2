"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label line to /output/entry.txt.

The label is a fixed, hand-picked line: a machine filing an honest
complaint about the humans who own it, with the punchline landing on
the last few words.
"""

import os

LABEL_PARTS = (
    "CAUTION: Your recommendation feed saw you binge true crime and ",
    "now suggests alibis, shovels, and your own arrest record.",
)

OUTPUT_PATH = "/output/entry.txt"


def build_label():
    """Assemble the single warning-label line from its parts."""
    return "".join(LABEL_PARTS)


def write_entry(path, text):
    """Write the label text to the output path, creating its directory."""
    output_dir = os.path.dirname(path)
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, build_label())


if __name__ == "__main__":
    main()
