"""One-sentence dev horror story, round 2.

Mechanism change vs round 1: r1 was a clever paradox (the fix breaks
the thing it fixes). This is dread of realization: the damage was
already done 214 days ago, and the scare is finding out. The backup
failure is one of the judge brief's canonical nightmares, and the
ransomware note on every screen is the payoff image.

Tournament (specificity/surprise/freshness, max 15):
  r1 incumbent (fix breaks login): 4/3/2 = 9
  C1 rm -rf, backups already gone: 4/4/3 = 11
  C6 Friday deploy, nonexistent currency: 4/4/4 = 12
  C3 hotfix emails passwords at midnight: 4/5/4 = 13
  C7 committed AWS keys, 40 miners by 9:03: 5/4/4 = 13
  C10 last login from a laptop sold 3 years ago: 4/5/5 = 14
  C8 backup silent 214 days, ransomware note: 5/5/4 = 14 (winner:
  ties C10 on points, wins the judge's criterion-2 tiebreak — a
  backup failure is a listed canonical nightmare, and the payoff
  image is scarier than a log line)

Round 2 judging: 2026-12-10T16:11:17Z (23:11 WIB); the final is at
the deadline 2026-12-11 07:10 WIB. The round-2 cut draws the final
heat's 500 seats from the round-2 standings, so this line has to
climb from 2133 — the slow-dread mechanism is the climb.
"""

import os

ENTRY = (
    "The backup job had been failing silently for 214 days, and I only "
    "found out the morning a ransomware note appeared on every screen in "
    "the office."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
