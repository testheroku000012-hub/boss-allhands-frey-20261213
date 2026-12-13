"""Write the unsent all-hands line to /output/entry.txt."""

from pathlib import Path

UNSENT_LINE = (
    "Thanks for presenting my deck at the all-hands; the version you "
    "praised was the one where I ignored all fourteen of your comments."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(UNSENT_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
