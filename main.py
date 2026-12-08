import os

ENTRY = (
    "JunkDrawer ($JUNK) is the first truly diversified coin, backed by "
    "dead batteries, mystery keys, and one Allen wrench in every wallet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
