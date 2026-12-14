"""A Face Like That.

Writes the one-line late excuse to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

ENTRY = (
    "Sorry, my houseplant leaned into the doorway looking thirsty "
    "and I couldn't walk past a face like that."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
