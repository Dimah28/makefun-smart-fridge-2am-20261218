"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: the premise (fridge message to the family
# group chat, 2 AM, fourth opening) must be there, punchline lands in
# the last words, relatable 2 AM specificity, a fresh angle rather
# than a stock fridge or diet joke, natural family-friendly English.
# So the premise is done in four words, the smart-device angle is
# "I log every visit", and the payoff is the cake's missing corner.
# The fridge judges with evidence, not a diet lecture.
ENTRY = (
    "2 AM, fourth opening: he whispered 'just looking' again — "
    "I log every visit, and the cake is missing a corner."
)


def main():
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
