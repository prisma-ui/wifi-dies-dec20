import os

LINE = "My backup plan is to stare at the router blinking red, whisper "
LINE += "'please' like it's a hostage negotiation, then discover I own books and a window."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
