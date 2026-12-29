import os

LINE = "I swear I thought you had the spare, which is why I'm napping in your coat pocket while you negotiate with the doorbell."


def main():
    # Gate guard: one sentence, 1-200 chars, written exactly as LINE.
    assert 1 <= len(LINE) <= 200 and LINE.endswith(".") and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
