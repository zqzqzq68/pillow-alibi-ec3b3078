"""The Pillow's Alibi: one funny line, spoken by a guilty pillow."""

import os

LINE = (
    "In my defense, I'm stuffed with feathers, not deadlines — "
    "your alarm screamed, I muffled it so your dreams could finish their meeting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
