"""One line spoken by your suitcase right after the trip.

Writes the chosen line (147 characters) to /output/entry.txt as UTF-8,
"I hauled four 'just in case' outfits, three fridge magnets, and a leaking
snow globe through two airports — my reward: a week unopened by the door."
one line, no trailing newline, no explanation.
"""
from pathlib import Path

LINE = (
    "I hauled four 'just in case' outfits, three fridge magnets, and a "
    "leaking snow globe through two airports — my reward: a week unopened "
    "by the door."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
