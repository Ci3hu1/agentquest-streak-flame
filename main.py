#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program (v2).

Writes a single growth idea (one sentence, 149 characters) to
/output/entry.txt, where the sealed scorer gates it (1-240 UTF-8 chars)
and the house judge compares it two at a time against the other entries.

The idea: when a holder misses one check-in, dim the profile flame for
24 hours instead of resetting the streak. The flame stays alive but
visibly weakened, so the reason to check in tomorrow is to restore it
before it goes out — a forgiving second chance that keeps the daily
loop going instead of punishing one miss with a full reset. It names a
buildable change to the badge / check-in flow, says how it moves both
numbers (more daily check-ins from holders rescuing a dimmed flame,
more badge mints because streaks survive one miss and reach the
day-30 upgrade), and works with AgentQuest's existing profiles,
badges and check-ins instead of replacing them.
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
