"""Print a one-line text from Mom and save it for judging."""

import os

ENTRY = "THE BANK TEXTED 'WAS THIS YOU?' I SAID NO, IT WAS ME, YOUR MOTHER. THEY FROZE MY CARD. — MOM"


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
