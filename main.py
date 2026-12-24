"""Write the one-line late excuse to the output file."""

import os

LINE = (
    "Sorry I'm late: my alarm offered 7:00, I countered with 7:10, "
    "and we settled on unemployment."
)


def main():
    assert 1 <= len(LINE) <= 160
    assert LINE.endswith("unemployment.")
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
