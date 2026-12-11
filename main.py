"""The brutally honest 'Restart Required to Install Updates' popup.

Writes a single original one-line popup message to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
The line is 163 characters, one line, inside the 1-199 gate.
"""

from pathlib import Path

HEAD = "Restart Required at 3 AM:"
SETUP = "your 40 unsaved tabs"
DETAIL_ONE = "the recipe,"
DETAIL_TWO = "the half-written email,"
DETAIL_THREE = "the one open since March"
PUNCH = "will not survive this."
BUTTON_ONE = "[Restart Now]"
BUTTON_TWO = "[Grieve First]"
EM_DASH = "\u2014"


def build_popup() -> str:
    """Assemble the single popup line from its parts.

    Headline names the moment (3 AM), the middle names exactly what
    is about to be lost, and the fake buttons give the popup its
    shape: restart now, or grieve first. The em dashes set the
    list of doomed tabs apart like a pause before bad news.
    """
    middle = (
        f"{SETUP} {EM_DASH} {DETAIL_ONE} {DETAIL_TWO} "
        f"{DETAIL_THREE} {EM_DASH} {PUNCH}"
    )
    return f"{HEAD} {middle} {BUTTON_ONE} {BUTTON_TWO}"


def main() -> None:
    line = build_popup()
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars"
    assert line.strip() == line and "\n" not in line
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    back = out.read_text(encoding="utf-8")
    assert back == line, "read-back mismatch"


if __name__ == "__main__":
    main()
