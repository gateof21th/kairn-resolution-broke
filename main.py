"""Write one funny line confessing a New Year's resolution already broken."""

from pathlib import Path

ENTRY = (
    "I resolved to answer texts the same day; by 9 a.m. I'd written a "
    "heartfelt apology for replying late — and left that in drafts too."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
