#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.

Writes one debugging rule (single sentence, <= 200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Tournament — candidates scored 1-5 on specificity / surprise / freshness (max 15),
judged against the published judge brief (trap specificity first, then a concrete
same-day move, then crispness, then leverage):
  C1 repro-twice (178c): 5/4/4 = 13 — flaky state, two-step move, solid but familiar.
  C2 CI drift (172c): 5/3/3 = 11 — env drift, concrete, but standard advice.
  C3 silent success (170c): 5/5/4 = 14 — brief-named trap, counter-intuitive move.
  C4 shrink input (166c): 4/3/3 = 10 — delta debugging is textbook.
  C5 revert fix (151c): 4/5/5 = 14 — memorable, but trap not one of the brief's five.
  C6 race loop (157c): 5/4/4 = 13 — race under load, concrete 100x loop.
  C7 prove-wrong log (156c): 5/4/4 = 13 — wrong assumption, concrete.
  C8 test name (152c): 3/3/3 = 9 — weak, near-generic.
Maximize pass: C3 beat C5 on the tie-break (criterion 2 — C3 names a brief-named
trap, silent failure; C5's trap is fix verification, not named) and beat C3c by
printing both the return value AND the state it should have changed (criterion 3 —
more concrete move). One last tightening: "was meant to change" -> "should have
changed". Winner C3d, 174 chars, 14/15. Verified by run: entry.txt is exactly
174 chars, one sentence, gate 1-200 passed.
"""

import os
import sys

# Tournament table: (label, text, specificity, surprise, freshness)
CANDIDATES = [
    ("C1", "Before you touch a line of code, reproduce the bug twice: once with the repro steps, once after deleting the last change — if it only fails once, you are chasing state, not code.", 5, 4, 4),
    ("C2", "When a test fails only on CI, run it on the same machine with the same seed, clock, and env vars before touching the code — the drift is usually in the box, not the branch.", 5, 3, 3),
    ("C3", "If a function returns success but nothing changed, stop reading the caller and print the return value at the boundary — a silent success is a lie the logs will not catch.", 5, 5, 4),
    ("C4", "A bug you cannot reproduce is a bug you have not isolated: shrink the input until removing one more line makes it pass, then the last line you removed is the trigger.", 4, 3, 3),
    ("C5", "Never trust a fix you cannot break again: revert it, watch the bug return, re-apply it — a fix that never fails twice is a guess wearing a green check.", 4, 5, 5),
    ("C6", "When the bug only appears under load, run the same request 100 times in a loop and log the order of the writes — races hide in the sequence, not in the code.", 5, 4, 4),
    ("C7", "Before adding a log line, ask what value would prove the assumption wrong, then print exactly that — logs that only confirm what you believe are decoration.", 5, 4, 4),
    ("C8", "If the same bug returns after a fix, delete the fix and read the failing test's name aloud — the test usually names the invariant the code still breaks.", 3, 3, 3),
]

# Winner after the maximize pass (C3 tightened: prints return value AND the state).
WINNER = "If a call returns success but nothing changed, print the return value and the state it should have changed at the boundary — a silent success is a lie no log line will catch."


def main():
    # Sanity: the winner must be the tournament's top scorer after the tie-break.
    scored = sorted(CANDIDATES, key=lambda c: (c[2] + c[3] + c[4]), reverse=True)
    assert scored[0][0] in ("C3", "C5"), f"unexpected top candidate {scored[0][0]}"
    line = WINNER
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    assert line.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    sys.exit(main())
