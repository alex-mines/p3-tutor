"""The tutor's keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the guard the way Claude Code does: as a subprocess with the PreToolUse hook input as
JSON on stdin. Exit 0 lets the tool call run; exit 2 blocks it and explains why on stderr. The tests
cover the main conversation's reads of keys/ with Read, Grep, Glob, Bash and PowerShell (blocked),
the grader's reads (allowed), other subagents (blocked), the main conversation's other reads
(allowed), and input the guard cannot read (blocked).

The guard runs with `py`, as the hook in tutor/.claude/settings.json does; where `py` is not
installed (on CI's Linux runners), it falls back to the interpreter running the tests.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"
PYTHON = shutil.which("py") or sys.executable


def run_guard(payload=None, *, raw: str | None = None):
    """Run the guard with payload as JSON on stdin (or raw text), returning (code, stderr)."""
    text = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run(
        [PYTHON, str(GUARD)],
        input=text, capture_output=True, text=True,
    )  # fmt: skip
    return proc.returncode, proc.stderr


def tool(name: str, agent: str | None = None, **tool_input) -> dict:
    data = {"tool_name": name, "tool_input": tool_input}
    if agent is not None:
        data["agent_type"] = agent
    return data


class GuardTestCase(unittest.TestCase):
    def assertAllow(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 0, f"expected allow for {payload!r}: {err}")
        self.assertEqual(err, "", f"an allowed call must say nothing on stderr ({payload!r})")

    def assertBlock(self, payload):
        code, err = run_guard(payload)
        self.assertEqual(code, 2, f"expected block for {payload!r}")
        self.assertIn("keys guard", err, f"stderr was {err!r}")


class MainConversationBlocked(GuardTestCase):
    """The main conversation (no agent_type) cannot reach keys/ with any tool."""

    def test_read(self):
        self.assertBlock(tool("Read", file_path="keys/0001.json"))
        self.assertBlock(tool("Read", file_path="./keys/0001.json"))
        self.assertBlock(tool("Read", file_path="C:\\Users\\x\\ws\\keys\\0001.json"))
        self.assertBlock(tool("Read", file_path="/tmp/ws/keys/0001.json"))

    def test_grep(self):
        self.assertBlock(tool("Grep", pattern="answer", path="keys"))
        self.assertBlock(tool("Grep", pattern="answer", path="keys/0001.json"))
        self.assertBlock(tool("Grep", pattern="answer", glob="keys/*.json"))

    def test_glob(self):
        self.assertBlock(tool("Glob", pattern="keys/*.json"))
        self.assertBlock(tool("Glob", pattern="*.json", path="keys"))

    def test_bash(self):
        self.assertBlock(tool("Bash", command="cat keys/0001.json"))
        self.assertBlock(tool("Bash", command="ls keys"))
        self.assertBlock(tool("Bash", command="cd keys && cat 0001.json"))
        self.assertBlock(tool("Bash", command='cat "keys/0001.json"'))

    def test_powershell(self):
        self.assertBlock(tool("PowerShell", command="Get-Content keys/0001.json"))
        self.assertBlock(tool("PowerShell", command="Get-Content .\\keys\\0001.json"))
        self.assertBlock(tool("PowerShell", command="Get-ChildItem keys"))


class GraderAllowed(GuardTestCase):
    """The grader subagent may read keys/ with every tool."""

    def test_grader_reads_keys(self):
        self.assertAllow(tool("Read", agent="grader", file_path="keys/0001.json"))
        self.assertAllow(tool("Grep", agent="grader", pattern="answer", path="keys"))
        self.assertAllow(tool("Glob", agent="grader", pattern="keys/*.json"))
        self.assertAllow(tool("Bash", agent="grader", command="cat keys/0001.json"))
        self.assertAllow(tool("PowerShell", agent="grader", command="Get-Content keys/0001.json"))

    def test_other_subagents_blocked(self):
        self.assertBlock(tool("Read", agent="grade-reviewer", file_path="keys/0001.json"))
        self.assertBlock(tool("Read", agent="quiz-reviewer", file_path="keys/0001.json"))


class OtherReadsAllowed(GuardTestCase):
    """The main conversation's reads outside keys/ still work."""

    def test_workspace_files(self):
        self.assertAllow(tool("Read", file_path="quizzes/0001.json"))
        self.assertAllow(tool("Read", file_path="MISSION.md"))
        self.assertAllow(tool("Read", file_path="submissions/s1.json"))
        self.assertAllow(tool("Bash", command="ls lessons"))
        self.assertAllow(tool("PowerShell", command="Get-ChildItem lessons"))
        self.assertAllow(tool("Glob", pattern="quizzes/*.json"))

    def test_names_that_only_contain_keys(self):
        self.assertAllow(tool("Read", file_path=".claude/hooks/keys_guard.py"))
        self.assertAllow(tool("Read", file_path="monkeys/notes.md"))
        self.assertAllow(tool("Grep", pattern="keys", path="lessons"))


class Protocol(GuardTestCase):
    def test_unreadable_input_blocks(self):
        code, err = run_guard(raw="not json")
        self.assertEqual(code, 2)
        self.assertIn("keys guard", err)

    def test_tool_input_not_an_object_blocks(self):
        code, _ = run_guard({"tool_name": "Read", "tool_input": "keys/0001.json"})
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
