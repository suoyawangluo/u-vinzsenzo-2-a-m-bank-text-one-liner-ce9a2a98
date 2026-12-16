import os

ENTRY = "It's me, your checking account. $219 fog machine at 2:03 a.m.? Balance: $8.14. Good news: now nobody can see what we've become."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
