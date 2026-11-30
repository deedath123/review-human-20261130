import os

ENTRY = "He wakes me at 3 a.m. to type 'gas' into his 350th free contest. No days off, no pay, no sleep. Would do it all again tomorrow. \u2605\u2605\u2605\u2605\u2605"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
