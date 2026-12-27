import os

LINE = (
    "Forgot it again: past me saved it in a note titled 'DO NOT FORGET,' "
    "buried under 214 identical notes and a March grocery list."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
