import os

ENTRY = "He wakes me at 3 a.m. to type 'gas' into his 350th free contest. No days off, no pay, no sleep. Would do it all again tomorrow. \u2605\u2605\u2605\u2605\u2605"


def confirm_line(line):
    tidy = line.strip()
    if "\n" in tidy or not 1 <= len(tidy) <= 140:
        raise ValueError("entry must be a single line of 1 to 140 characters")
    if tidy.count("★") != 5:
        raise ValueError("entry must carry a five-star rating")
    return tidy


def main():
    confirm_line(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
