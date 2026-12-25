"""Write the one-line late excuse to the output file."""

import os

LINE = (
    "Sorry I'm late: I dreamed I was already here, woke up, "
    "and had to commute twice."
)


def main():
    assert 1 <= len(LINE) <= 160
    assert LINE.endswith("twice.")
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
