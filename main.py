"""Your Houseplant's One-Line Review of You — make.fun entry."""

import os

ENTRY = "★★★☆☆ He apologizes out loud whenever he waters me late — sweet, but apologies aren't water, and now I lean toward the window like I'm eavesdropping on the sun."


def validate(entry):
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(entry)}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
