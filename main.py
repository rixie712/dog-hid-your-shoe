"""Dog texting entry, revised after team review.

A believable dog voice was the judge's second criterion, so the
text became an urgent field report: vacuum, mailman, and one shoe
hidden for the owner's own protection.
"""

import os

LINE = (
    "URGENT: the vacuum is awake, the mailman has returned, and I have "
    "bravely hidden your left shoe so neither of them can take you."
)


def main() -> None:
    # Guard the one-line format before writing: no stray whitespace,
    # no double spaces, and the text stays inside the length limit.
    line = LINE.strip()
    assert line == LINE and "\n" not in line and "  " not in line
    assert len(line) <= 160, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
