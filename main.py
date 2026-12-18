import os

LINE = "Sorry I'm 47 minutes late, Marta — I arrived at 8:03, hid in the supply closet for a 5-minute nap, and just woke up locked in with the mop."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
