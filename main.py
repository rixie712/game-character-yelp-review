import os

LINE = "★☆☆☆☆ He has died to the same spike pit 47 times and still calls it 'warming up'; I have seen the loading screen more than my own family."


def entry_line():
    return LINE


def main():
    """Write the game character's review where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())


if __name__ == "__main__":
    main()
