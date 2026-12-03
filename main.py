"""make.fun entry: Seven-Day Desk-Break Plan.

Writes a seven-day desk-break plan to /output/entry.txt: one routine
per day, five minutes or less, no equipment. Stdlib-only (os, sys);
no network; deterministic.

Design (from the published judge brief, criteria in order):
1. Safety first: the plan opens with "Move slowly, stay pain-free,
   stop any move that hurts"; risky-looking moves carry their own
   guardrail (slow neck rolls, one hand on desk for calf raises).
2. Specific each day: every move is named and numbered (reps or
   seconds) and every day carries its own duration (3-5 min).
3. Followable cold: plain verbs, no equipment, each day is
   self-contained -- a beginner can start on any day with no setup.
4. Real desk strain: the week covers neck, shoulders, chest, eyes
   (20-20-20), lower back, hips, legs, wrists, posture, and a
   breathing reset -- all four elements the brief names (stretches,
   eye rest, posture work, breathing reset).
"""

import os
import sys

TEXT = (
    "Seven-Day Desk-Break Plan \u2014 5 minutes a day, no equipment. "
    "Move slowly, stay pain-free, stop any move that hurts.\n"
    "Day 1 \u2014 Neck release (4 min): chin tucks x10 slow; "
    "ear-to-shoulder hold 20 sec each side; shoulder rolls x10 each way.\n"
    "Day 2 \u2014 Chest & shoulders (5 min): arms-wide chest stretch "
    "30 sec x2; shoulder-blade squeezes x12; arm circles x10 each way.\n"
    "Day 3 \u2014 Eye rest (3 min): look 20 feet away 20 sec, repeat x3; "
    "slow blinks x10; cover eyes with warm palms 30 sec. All day: every "
    "20 min, look away 20 sec (20-20-20).\n"
    "Day 4 \u2014 Lower back (5 min): seated twist 30 sec each side; "
    "standing side bends x10 each side; pelvic tilts x12, slow.\n"
    "Day 5 \u2014 Hips & legs (5 min): seated march x20; ankle circles "
    "x10 each way; calf raises x15, one hand on desk.\n"
    "Day 6 \u2014 Wrists & posture (4 min): wrist circles x10 each way; "
    "finger spreads x10; sit tall, chin tucked, hold 30 sec x3.\n"
    "Day 7 \u2014 Breathing reset (5 min): box breathing 4-4-4-4 x6 "
    "rounds; slow neck rolls x5 each way; full-body reach 30 sec."
)

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} outside 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
