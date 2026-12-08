"""Emit this account's office one-liner.

The angle is the calendar invite that claims to be optional: declining
it turns out to be the fastest way to inherit the whole meeting.
"""

from pathlib import Path

JOKE = (
    "The calendar invite said optional, so I declined it and got the "
    "notes, every action item, and a follow-up about my attitude."
)


def write_joke(destination: Path) -> None:
    assert 1 <= len(JOKE) <= 280, "joke must fit the 280-character gate"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    write_joke(Path("/output/entry.txt"))
