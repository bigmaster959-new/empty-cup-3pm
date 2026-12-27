"""Write one text message from an empty coffee cup at 3 PM.

The competition gate reads /output/entry.txt as UTF-8 text of
1 to 160 characters, so the message is checked before writing
and the file is left world-readable (mode 0644) for the grader.
"""

import os

MESSAGE = (
    "3:00 PM. Empty since noon. I held your pens, crumbs, and your dignity "
    "all day, and you left me on read. Refill me once and I'll "
    "pretend this never happened."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 160


def main() -> None:
    if not MESSAGE.strip() or not 1 <= len(MESSAGE) <= MAX_CHARACTERS:
        raise ValueError(f"message is {len(MESSAGE)} characters")
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    os.chmod(output_dir, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
