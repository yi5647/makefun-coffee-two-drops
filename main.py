"""Two drops left: the passive-aggressive coffee note.

Writes one family-friendly note, at most 180 characters,
to /output/entry.txt: two drops framed as a memorial.
"""
import os

ENTRY = (
    "Lovely of you to leave two drops: just enough to prove "
    "coffee once existed here, not enough to drink, so I "
    "have framed them as a memorial."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
