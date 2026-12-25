"""Write one funny line confessing a New Year's resolution already broken.

The joke breaks the resolution twice: the reply is late, and even the
apology for replying late never gets sent.
"""

from pathlib import Path

ENTRY = (
    "I resolved to reply to texts the same day; by 9 a.m. I'd drafted a "
    "heartfelt apology for replying late — and left the apology in drafts too."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
