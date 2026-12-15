import os

LINE = (
    "I deployed to production Friday 5pm my time — 9am Saturday for users. "
    "I didn't ruin my weekend; I outsourced it to theirs."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
