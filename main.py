"""Your Wallet's One-Line Yelp Review of Your Spending — a make.fun entry.

Writes one line, a worn-out wallet's Yelp review of the person who keeps
emptying it, to /output/entry.txt. Star-rating energy up front, a specific
2:13am impulse buy in the middle, and the wallet's verdict at the end.
"""

import os

# Bounty gate: a single line of 1-199 characters (this review is 183).
MAX_CHARS = 199

# The one-liner itself: one star up front, the 2:13am impulse buy in the
# middle, and the wallet's verdict as the closing punchline.
REVIEW = (
    "★☆☆☆☆ Would not be emptied again: he starves me all month, then "
    "shakes me upside-down at 2:13am for a $47 LED toilet light and "
    "blames me when rent bounces. I hold cards, not miracles."
)


def main() -> None:
    # Fail loudly rather than submit a line outside the 1-199 char gate
    # or split across lines.
    if not 1 <= len(REVIEW) <= MAX_CHARS or "\n" in REVIEW:
        raise ValueError(
            f"review must be one line of 1-{MAX_CHARS} chars, "
            f"got {len(REVIEW)} chars"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
