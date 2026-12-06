"""Machine-Written Warning Labels, One Line Each.

Writes a single one-line warning label to entry.txt.
Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "CAUTION: Pointing your phone at the QR menu does not summon "
    "the waiter; he has seen you scan it twice and chosen violence."
)


def build_label():
    """Return the single warning-label line."""
    return ENTRY


def write_entry(path, text):
    """Write the label text to path, exactly as given."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    write_entry(path, build_label())


if __name__ == "__main__":
    main()
