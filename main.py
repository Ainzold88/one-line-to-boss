"""Write the one-line entry for the make.fun boss bounty to /output/entry.txt."""

import os

ENTRY = (
    'Dear boss, the "quick question" at 4:55 p.m. on Friday is why '
    "my out-of-office reply now answers before you finish typing. "
    "Respectfully, the intern."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
