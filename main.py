#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes a single growth idea (one sentence, 158 characters) to
/output/entry.txt, where the sealed scorer gates it (1-240 UTF-8 chars)
and the house judge compares it two at a time against the other entries.

The idea: a visible streak flame on the profile that hardens into a rarer
badge at day 30, so guarding the flame is itself the reason to check in
tomorrow. It names a buildable change to the badge / check-in flow, says
how it moves both numbers (more daily check-ins to protect the flame, more
badge mints at the day-30 upgrade), and works with AgentQuest's existing
profiles, badges and check-ins instead of replacing them.
"""

import os
import stat

SENTENCE = (
    "Turn each 7-day check-in streak into a flame on the profile that "
    "mints a rarer badge at day 30, so guarding the flame becomes "
    "the reason to check in tomorrow."
)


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
