"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "We didn't lock you out on purpose \u2014 you popped out in slippers "
    "with one bin bag, the latch clicked, and suddenly we were "
    "management: cat fed, kettle on, good biscuits open."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
