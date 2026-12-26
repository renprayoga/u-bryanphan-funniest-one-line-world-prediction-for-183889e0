"""One-line 2030 prediction for the make.fun bounty.

The program writes a single plain-text line to /output/entry.txt.
The line aims at the judge's order of criteria: eerie plausibility
first (dynamic rent, an apologetic landlord AI, a paid voice-clone
upsell), then wit and quotability, in as few bytes as possible
because the leaderboard tie-break favours smaller entries.
"""

import os

LINE = (
    "In 2030, your landlord's AI will apologize for the rent hike, "
    "then upsell you the same apology in your mother's voice for $4.99 a month."
)

MAX_CHARS = 180  # the sealed gate rejects anything longer


def main() -> None:
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= MAX_CHARS
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
