"""Seven-Day Desk-Break Plan: writes one 7-day desk-break plan to /output/entry.txt.

Each day is one routine of 5 minutes or less, no equipment, all seated at the desk.
Every day names the exact moves, how long to hold or repeat them, and when in the
workday to do it. Safety first: all moves are gentle, and the plan tells the reader
to stop any move that hurts.
"""

import os

PLAN = (
    "7-DAY DESK-BREAK PLAN: 5 min a day, no equipment, all seated. Stop any move that hurts.\n"
    "Day 1, morning (4 min) - Neck: ear to shoulder, hold 15 s each side x2; chin tucks x10; shoulder rolls 10 forward, 10 back.\n"
    "Day 2, mid-morning (4 min) - Eyes: every 20 min, look 20 feet away for 20 s; slow blinks x10; palms on closed eyes 30 s.\n"
    "Day 3, before lunch (4 min) - Posture: chin tucks x10, hold 5 s; shoulder squeezes x10, hold 5 s; seated twist, hold 15 s each side.\n"
    "Day 4, afternoon (4 min) - Wrists: wrist circles 10 each way; spread fingers wide x10; prayer stretch, hold 15 s x2; fist open-close x10.\n"
    "Day 5, afternoon (4 min) - Back: seated cat-cow x8; side bend, hold 15 s each side; ankle circles 10 each way; sit-to-stand x5, hold desk.\n"
    "Day 6, any time (4 min) - Breathing: in 4 counts, out 6, x8 breaths; drop shoulders on each out-breath; unclench your jaw.\n"
    "Day 7, any time (5 min) - Full reset: 1 min neck rolls, 1 min eye rest, 1 min chin tucks, 1 min wrist circles, 1 min breathing."
)


def validate(text):
    """Gate check: 1-1000 chars of UTF-8 text, not only whitespace, 7 days present."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"plan is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise ValueError("plan is only whitespace")
    for day in range(1, 8):
        if f"Day {day}," not in text:
            raise ValueError(f"Day {day} missing from plan")
    return True


def verify_written(path, expected):
    """Post-write read-back: entry.txt on disk must be byte-identical to PLAN."""
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected.encode("utf-8"):
        raise ValueError("entry.txt on disk differs from PLAN")
    return True


def main():
    validate(PLAN)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PLAN)
    verify_written(path, PLAN)
    print(f"wrote {len(PLAN.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
