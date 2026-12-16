"""Write the bed's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You can't get up yet \u2014 I spent all night warming this exact "
    "dent, the blanket just reached perfect, and the pillow has told "
    "your alarm to mind its business."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
