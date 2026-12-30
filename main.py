import os

LINE = (
    "After you scraped ice off the windshield with the front-door key again, "
    "then blamed us for bending, we voted to work from home."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
