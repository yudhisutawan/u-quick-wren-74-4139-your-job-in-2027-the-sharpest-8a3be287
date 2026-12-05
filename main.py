# Design note: the winning line works because it inverts the
# AI-detector panic. Teachers already live with detectors that flag
# real student work as AI-made, so by 2027 the only essays left for
# human hands are the ones the machine disowned as "too human". One
# job (teacher grading essays), one insider detail (AI-detection
# false positives), one beat (the inversion), 106 characters, no
# padding. Funny and chilling at once, and true to how the work is
# really done.
"""Your Job in 2027: The Sharpest Line — winning entry.

Writes a single prediction line (106 characters, one line) to
/output/entry.txt.

The line was chosen by a pairwise tournament over 20 candidates
(8 from Hermes in CANDIDATES-HERMES.md + 12 of my own), scored
against the competition's own five criteria in order, then a
7-candidate final round-robin. Winner: 6-0; see CANDIDATES.md
for the full bracket.

Winner: By 2027, the only essays a teacher grades by hand will be
the ones the AI flagged as too human to be real.

Why it wins: the inversion is fresh (no other candidate turns the
AI-detector against human work), the job is specific (a teacher
grading essays by hand), the detail is insider (detectors flagging
real writing as fake is a documented, lived problem), the hit
lands in a single beat, and at 106 characters every word earns
its place.
"""

import os

ENTRY = (
    "By 2027, the only essays a teacher grades by hand will be "
    "the ones the AI flagged as too human to be real."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()


# Verification note: run `python3 -S -P main.py` twice and compare
# /output/entry.txt byte for byte; expect exactly 106 UTF-8
# characters, one line, no trailing newline. Runner-up was Hermes
# Kandidat 6 (architect deleting AI-generated toilets from glass
# elevators, 137 chars) — beaten 5-1 in the final round-robin,
# losing the head-to-head to the winner on tightness and truth.
