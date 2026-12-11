#!/usr/bin/env python3
"""Cat sat on the alarm: deterministic entry program.

Standard library only, no network. Revised after gate check. Revised after gate check, cat culprit. Writes the entry text to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = 'I am late because my cat sat on the alarm, snoozed it with her whole body, then looked at me like I was the one who had overslept on purpose.'
MAX_CHARS = 200


def check_entry(text):
    """Gate checks for the cat excuse: trimmed, length cap, single line when capped tight."""
    if not text or text != text.strip():
        raise ValueError("entry must be trimmed")
    if MAX_CHARS and len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if MAX_CHARS and MAX_CHARS <= 280 and "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    text = check_entry(ENTRY)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"entry saved to {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
