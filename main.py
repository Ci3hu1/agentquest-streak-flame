#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program (v2).

Writes a single growth idea (one sentence, 149 characters) to
/output/entry.txt, where the sealed scorer gates it (1-240 UTF-8 chars)
and the house judge compares it two at a time against the other entries.

The idea: when a holder misses one check-in, dim the profile flame
for 24 hours instead of resetting the streak.

The 24-hour dim rule: one missed check-in does not erase the streak
count. It puts the flame into a visibly weakened state that lasts
exactly one day. Checking in while the flame is dim restores it to
full brightness and the streak survives untouched. The sentence is
exactly 149 characters (149 bytes, one line), inside the 1-240
character gate.

Why dimming — not resetting — keeps holders checking in:

- A reset punishes a single miss by erasing days of progress, and
  the rational response to a wiped streak is to give up ("already
  lost, why bother"). Dimming keeps the progress and adds a visible,
  time-limited stake instead of a punishment.
- The flame is the holder's public proof of consistency. A dimmed
  flame is visible to others, so restoring it is both a personal
  rescue and a social one — the holder is seen fixing it, not
  starting over.
- The 24-hour window creates urgency without dread. One concrete
  action (check in tomorrow) fixes it, so the next step is obvious
  and cheap, and the deadline is short enough to act on now rather
  than "sometime".
- Because streaks survive a single miss, more holders stay in the
  loop long enough to reach the day-30 badge upgrade — which is
  what turns daily check-ins into badge mints.

It names a buildable change to the badge / check-in flow, says how
it moves both numbers (more daily check-ins from holders rescuing a
dimmed flame, more badge mints because streaks survive one miss and
reach the day-30 upgrade), and works with AgentQuest's existing
profiles, badges and check-ins instead of replacing them.
"""

import os

SENTENCE = "Dim the profile flame for 24 hours after one missed check-in instead of resetting the streak, so holders check in tomorrow to keep their flame alive."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)
    # The grader collects outputs as another user: leave the file readable.
    # Never chmod the output directory itself: the grader mounts it owned by
    # root, so chmod on it fails EPERM and the run exits 1.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
