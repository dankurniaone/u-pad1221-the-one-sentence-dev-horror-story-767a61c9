"""One-sentence dev horror story: the fix is the break.

Mechanism: Friday-night deploy, concrete time, and a reversal — the bug
being fixed was the only thing keeping 40,000 users logged in. The scare
lands on the last clause: the fix is what breaks it.
"""

import os

LINE = "Friday at 5:58 p.m. I deployed the fix for the login bug, and the bug was the only thing holding the login page up for 40,000 users."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
