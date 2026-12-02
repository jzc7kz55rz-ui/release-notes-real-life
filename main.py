"""One original line for make.fun's "Release Notes From Real Life" bounty."""

from pathlib import Path

LINE = "v2.4.1 — Fixed: the alarm now snoozes itself. Known issue: the snooze button has gained sentience and negotiates in five-minute increments."
LIMIT = 160  # the gate takes 1..160 characters; the line must fit


def entry_text():
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, "entry must fit the gate"
    return text


def main():
    try:
        target = Path("/output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
