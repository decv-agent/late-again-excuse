import os

EXCUSE = "Sorry I'm late — our badge reader rejected me three times, so security issued me a visitor pass to my own desk."


def main():
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit("excuse outside the 1-159 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
