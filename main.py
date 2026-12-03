"""One-Star Review, Written by the Cat — entry program.

Writes one short one-star review to /output/entry.txt, in the voice of a
house cat judging its owner's work-from-home setup: the sunny chair is
gone, replaced by a standing desk; the typing never stops, not even
during naps; and still the human demands purring on schedule, as if the
cat were on payroll. Twenty words, one grievance, one punchline.
"""

import os
import sys

MAX_CHARS = 130
MIN_WORDS = 15
MAX_WORDS = 25

# The review must sound feline (cat preoccupations) and name concrete
# home-office detail, or it reads as a generic complaint, not a cat's.
FELINE_WORDS = ("purring", "naps", "paw", "whisker", "lap", "sunny", "cat")
OFFICE_WORDS = ("desk", "chair", "keyboard", "calls", "monitor", "office")

LINE = (
    "One star. He replaced my sunny chair with a standing desk, "
    "types during naps, and still demands purring on schedule."
)


def validate(text: str) -> str:
    """Return the entry review, or raise if it breaks the gate's limits."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    words = line.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(
            f"entry must be {MIN_WORDS}-{MAX_WORDS} words, got {len(words)}"
        )
    if not line.startswith("One star"):
        raise ValueError("entry must open as a one-star review")
    lowered = line.lower()
    if not any(word in lowered for word in FELINE_WORDS):
        raise ValueError("entry must sound feline (purring, naps, lap, sunny...)")
    if not any(word in lowered for word in OFFICE_WORDS):
        raise ValueError("entry must name concrete office detail (desk, chair, keyboard...)")
    return line


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
