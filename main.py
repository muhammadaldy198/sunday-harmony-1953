"""Write the twentieth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "Our choir director read your text, set 'still waiting' to music, "
    "and now 24 sopranos harmonize my shame every Sunday."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
