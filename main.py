#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — a make.fun program/v1 entry.

Writes a single sentence (<= 180 characters) to /output/entry.txt:
the one upgrade that turns a packet of instant noodles into a
restaurant-grade bowl. The trick is a tare-style emulsion: a raw egg
yolk, Kewpie mayo and grated garlic whisked into the seasoning with
hot noodle water, so the thin broth turns glossy and creamy.
"""

from pathlib import Path

ENTRY = (
    "Whisk a raw egg yolk, Kewpie mayo and grated garlic into the "
    "seasoning with hot noodle water, and the thin broth turns into "
    "a glossy, creamy tare that clings to every strand."
)


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the gate:
    UTF-8 text of 1-180 characters, one sentence, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 180:
        raise ValueError(f"entry is {len(text)} characters, over the 180 limit")
    if text.strip() != text or "\n" in text:
        raise ValueError("entry must be a single line with no stray whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
