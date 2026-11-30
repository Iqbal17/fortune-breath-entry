"""Fortune in One Breath -- one-sentence fortune for a person living in 2026.

DECISION RECORD (pass 1)
The judge weighs, in order: (1) reads as a single-sentence fortune for a
2026 human, (2) wisdom that still holds a week later, (3) memorability
(rhythm / image / turn of phrase, no gimmick), (4) speaks to 2026 (screens,
speed, uncertainty), (5) leaves the reader something to carry (generous
counsel, not a scolding or a slogan). Every candidate below is one sentence.

Candidate A (82 chars) -- REJECTED, over the gate:
  "When the feed never ends, let your attention be the one thing you
  choose to spend."
  Wise and on-topic (attention as a scarce resource), but 82 chars fails
  the 1-80 gate outright, so it can never be judged. Also a little wordy;
  the turn of phrase lands soft.

Candidate B (59 chars):
  "Put the phone down and the world quietly comes back to you."
  Passes (1) and (4) and is gentle, but it is a command -- close to a
  scolding -- which weakens (5), and "quietly comes back to you" is pleasant
  without being memorable; no image or twist survives a second reading, so
  it loses (3).

Candidate C (59 chars) -- CHOSEN in pass 1:
  "The feed will not miss you, but the people beside you will."
  (1) a single sentence, plain fortune-cookie shape; (2) the insight --
  an endless feed does not need you, the people near you do -- is still
  true a week later; (3) the pivot on "but" is the memorable turn, the
  same verb "miss" carrying two meanings; (4) "the feed" names 2026 life
  directly, and "beside you" answers the screen with presence; (5) it
  counsels by contrast, never by scolding -- it gives the reader a reason
  to look up, not an order. Short (59 chars), safely inside the gate.

Candidate D (80 chars):
  "In a world that refreshes itself every second, your patience is the
  rarest news."
  Strong image and very 2026 ("refreshes"), but exactly 80 chars leaves
  zero margin -- a trailing newline or any recount would fail the gate.
  "Rarest news" is also slightly gimmicky, a pun that wears thin, so it
  loses (3) to C's cleaner turn.

Candidate E (72 chars):
  "Scroll less, and the life waiting beyond the screen will find you
  again."
  Warm and generous (5), and clearly 2026 (4), but "scroll less" opens as
  a scolding and "will find you again" is a familiar, slightly slogan-like
  comfort; it has no twist to carry, so it loses (3) to C.

Why C wins: it is the only candidate that scores on all five criteria at
once -- a real fortune shape, a durable insight, a two-meaning verb as its
turn, a direct 2026 image, and counsel that invites rather than orders.

PASS 2 (revision): "will not miss you" -> "will never miss you"
(61 chars). "Never" sharpens the contrast the whole line turns on -- the
feed's indifference becomes absolute, which makes the second clause land
harder -- and the rhythm gains a beat ("will NE-ver miss you, but...").
The line stays one sentence, stays well inside the gate, and the program
gains a self-check that asserts the gate before writing.
"""

import os

FORTUNE = "The feed will never miss you, but the people beside you will."


def main() -> None:
    # Exactly one sentence, 61 chars, no trailing newline: the gate counts
    # the whole file, so the file holds only the line itself.
    line = FORTUNE.strip()
    assert 1 <= len(line) <= 80, "fortune outside the 1-80 char gate"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    assert "\n" not in line, "must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
