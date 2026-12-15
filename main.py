"""One-line excuse, in the alarm clock's own voice, for not waking its owner."""

import os
from pathlib import Path

ENTRY = (
    "At 6:59 I screamed, you buried me under the pillow and hit snooze "
    "4 times — congratulations, we both called in sick."
)
MAX_CHARS = 200


def validate(text: str) -> None:
    assert text.strip(), "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, limit {MAX_CHARS}"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
