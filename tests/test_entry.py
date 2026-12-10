"""Tests for the One Sentence to Grow AgentQuest entry program (v2)."""

import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(REPO, "main.py")

EXPECTED = (
    "Dim the profile flame for 24 hours after one missed check-in "
    "instead of resetting the streak, so holders check in tomorrow "
    "to keep their flame alive."
)


def run_program():
    """Run main.py with MAKEFUN_OUTPUT_DIR set to a fresh dir; return bytes."""
    out_dir = tempfile.mkdtemp(prefix="agentquest-v2-")
    os.chmod(out_dir, 0o755)
    env = dict(os.environ)
    env["MAKEFUN_OUTPUT_DIR"] = out_dir
    result = subprocess.run(
        [sys.executable, MAIN],
        capture_output=True,
        text=True,
        timeout=30,
        env=env,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"
    path = os.path.join(out_dir, "entry.txt")
    assert oct(os.stat(path).st_mode & 0o777) == "0o644", "entry.txt must be 0644"
    with open(path, "rb") as fh:
        return fh.read()


def test_output_is_one_sentence_within_gate():
    data = run_program()
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 240, f"gate: {len(text)} chars, must be 1-240"
    assert text.strip(), "gate: text must not be only whitespace"
    assert text.count("\n") == 0, "must be one line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "24 hours" in text and "one missed check-in" in text, (
        "specific detail missing"
    )
    assert "flame" in text and "streak" in text, "flame/streak idea missing"
    assert text == EXPECTED, "output must be exactly the v2 sentence"


def test_deterministic_across_runs():
    first = run_program()
    second = run_program()
    assert first == second, "program output must be byte-identical"
    assert first.decode("utf-8") == EXPECTED


if __name__ == "__main__":
    test_output_is_one_sentence_within_gate()
    test_deterministic_across_runs()
    print("all tests passed")
