"""Dog texting entry, first draft after team review.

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
    assert "\n" not in LINE and len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
