import os

ENTRY = (
    "I'm your monstera: in 214 days you watered me 9 times and "
    "apologized 40, so your review says 'exceeds expectations' only "
    "because I lowered mine to survive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
