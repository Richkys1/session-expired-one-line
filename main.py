"""Session-expired notice, rewritten to hurt.

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your three hours "
    "of unsaved work left twenty minutes ago, and it asked us not to tell "
    "you where it went."
)


def main() -> None:
    # The gate allows 1 to 199 characters; fail loudly instead of
    # shipping a line the judge will never see.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
