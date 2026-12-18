"""2 AM, fourth visit: the leftovers have opinions now."""

from pathlib import Path
import os

JUDGMENT = (
    "Fourth visit tonight: the leftovers have started a group chat "
    "and voted you 'most likely to call this a snack'."
)
MAX_CHARS = 180


def verdict() -> str:
    assert len(JUDGMENT) <= MAX_CHARS, f"{len(JUDGMENT)} over {MAX_CHARS}"
    assert JUDGMENT.startswith("Fourth visit"), "count the visits"
    assert "group chat" in JUDGMENT, "the leftovers organized"
    assert "\n" not in JUDGMENT
    return JUDGMENT


def main() -> None:
    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(verdict() + "\n", encoding="utf-8")
    print(verdict())


if __name__ == "__main__":
    main()
