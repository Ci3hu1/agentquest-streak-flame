"""Tests for the One Sentence to Grow AgentQuest entry program."""

import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(REPO, "main.py")
OUT = "/tmp/agentquest-entry-test"


def run_program(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    env = dict(os.environ)
    result = subprocess.run(
        [sys.executable, MAIN],
        capture_output=True,
        text=True,
        timeout=30,
        env=env,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"
    # main.py writes to /output; mirror the run here by reading /output.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        return fh.read()


def test_output_is_one_sentence_within_gate():
    text = run_program(OUT)
    assert 1 <= len(text) <= 240, f"gate: {len(text)} chars, must be 1-240"
    assert text.strip(), "gate: text must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "7-day" in text and "day 30" in text, "specific detail missing"
    assert "flame" in text and "badge" in text, "badge/check-in idea missing"


def test_deterministic_across_runs():
    first = run_program(OUT)
    second = run_program(OUT)
    assert first == second, "program output must be byte-identical"
    assert first == (
        "Turn each 7-day check-in streak into a flame on the profile that "
        "upgrades into a rarer badge at day 30, so guarding the flame becomes "
        "the reason to check in tomorrow."
    )


if __name__ == "__main__":
    test_output_is_one_sentence_within_gate()
    test_deterministic_across_runs()
    print("all tests passed")
