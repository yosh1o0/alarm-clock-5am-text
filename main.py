"""Writes one 5 A.M. alarm-clock text to /output/entry.txt."""

import os

LINE = (
    "It's 5:00. I kept my promise from last night, even though we both knew you were lying when you set me."
)


def main() -> None:
    target_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
