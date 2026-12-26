import os

ENTRY = "To whoever left two drops: congratulations, you invented homeopathic coffee. Please refill the pot you so bravely almost finished."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
