#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter - make.fun entry.

Deterministic: no network, no randomness, no clock. Writes a single
formal one-line resignation memo from a house cat to /output/entry.txt
(falling back to output/entry.txt beside this script).
"""

from pathlib import Path

ENTRY = (
    "Effective immediately, I resign: 214 closed bathroom doors, "
    "a 6:03 a.m. breakfast shift, and zero promotions despite "
    "three years of yowling."
)


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    words = entry.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    if "\t" in entry:
        raise ValueError("entry must not contain tabs")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not entry.endswith((".", "!", "?")):
        raise ValueError("entry must end with terminal punctuation")
    # Brief-specific checks: formal resignation voice plus a concrete
    # working-condition anchor (time / feeding / yowling detail).
    lowered = entry.lower()
    if "resign" not in lowered:
        raise ValueError("entry must state the resignation")
    if not lowered.startswith(("effective immediately", "dear management")):
        raise ValueError("entry must open in a formal memo voice")
    anchors = ("a.m.", "breakfast", "yowling", "litter", "feeding")
    if not any(anchor in lowered for anchor in anchors):
        raise ValueError("entry must anchor a concrete working condition")
    if not any(ch.isdigit() for ch in entry):
        raise ValueError("entry must carry a specific numeric detail")


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"words: {len(ENTRY.split())}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
