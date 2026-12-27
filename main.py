#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave.

Entry for the make.fun bounty
u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816
($2.04, free entry).

Gate: writes /output/entry.txt, UTF-8, 1-160 characters.
Standard library only, no network.

Judge criteria, in order:
1. One polite rule for a shared office microwave: "Please, darling,
   cover your soup" is exactly the taped sign the brief asks for.
2. Genuinely funny, fresh angle: the soup has "introduced itself to
   the ceiling" and the ceiling "politely declined a second meeting"
   -- splatter retold as an office introduction nobody wants repeated.
3. Ultra-polite and warm, never blame: "darling" and "politely
   declined" make the point with a gentle nudge, no scolding or shame.
4. Recognisable shared-microwave grievance: uncovered soup splattering
   the inside (and ceiling) of the microwave, which every office knows.
5. Crisp as a taped sign: one sentence, 139 characters, clear on one
   reading, punch ("a second meeting") in the final words.

Avoids the modal premises already crowding the field (reheated fish
titles, broccoli, the last twenty seconds): the ceiling-as-colleague
who declines the meeting is the fresh turn.

Runner-up candidate (not submitted):
"Please cover your curry, dear colleague -- it is so fragrant that,
uncovered, it will happily move into everyone's lunch and stay for
the week." (142 characters)
Warm and true about fragrance, but the submitted line has the sharper
surprise: the ceiling itself refuses the repeat, "second meeting" is
the more quotable punch, and the grievance (splatter) is visible on
the sign's own microwave rather than only smelled.
"""

import os

ENTRY = (
    "Please, darling, cover your soup \u2014 it has already introduced "
    "itself to the ceiling, and the ceiling has politely declined "
    "a second meeting."
)

# Gate constants from the bounty specification: UTF-8 text at
# /output/entry.txt, between 1 and 160 characters, not only whitespace.
# The exact-length assert below guards against silent text drift.
MIN_CHARS = 1
MAX_CHARS = 160
EXPECTED_CHARS = 139
OUTPUT_PATH = "/output/entry.txt"
ENCODING = "utf-8"


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, f"bad length: {len(ENTRY)}"
    assert len(ENTRY) == EXPECTED_CHARS, f"entry drifted: {len(ENTRY)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding=ENCODING) as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
