# SPDX-License-Identifier: MIT
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart notification to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, single line.
"""

import os

LINE = (
    "Restart required in 10 minutes: yes, we saw the 40 unsaved tabs, "
    "the half-typed email, and the form that expires \u2014 we're still "
    "closing everything to move one icon two pixels. [Now] [Snooze (lying)]"
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    encoded = LINE.encode("utf-8")
    assert 1 <= len(encoded) <= 199, len(encoded)
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
