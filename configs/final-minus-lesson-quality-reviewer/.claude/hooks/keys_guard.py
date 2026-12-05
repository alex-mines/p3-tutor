"""PreToolUse guard: keeps keys/ away from every agent except the grader subagent.

Claude Code sends the hook a JSON object on stdin. Inside a subagent it carries
agent_type (the subagent's name); in the main conversation it does not.
Exit 0 lets the call go ahead; exit 2 blocks it and shows stderr to the model.
"""

import json
import re
import sys

ALLOWED_AGENTS = {"grader"}

# "keys" as a whole path segment: keys/0001.json, ./keys, C:\...\keys\0001.json,
# "keys", keys* - but not keys_guard.py or monkeys/.
KEYS_SEGMENT = re.compile(r"(?:^|[\s/\"'=:(*,;|&<>])keys(?:$|[/\s\"'*?,;)|&<>])", re.IGNORECASE)

# The tool_input fields that name what a tool reads, per tool.
FIELDS = {
    "Read": ["file_path"],
    "Grep": ["path", "glob"],
    "Glob": ["pattern", "path"],
    "Bash": ["command"],
    "PowerShell": ["command"],
}

BLOCK_MESSAGE = (
    "Blocked by the keys guard: the answer keys in keys/ are open only to the grader "
    "subagent. Do not read, search or list keys/ here; to grade a submission, start the "
    "grader subagent with the Agent tool and give it the quiz's and the submission's paths."
)


def touches_keys(tool_name, tool_input):
    fields = FIELDS.get(tool_name)
    if fields is None:
        # A tool this guard is not registered for: check every string argument.
        fields = [k for k, v in tool_input.items() if isinstance(v, str)]
    for field in fields:
        value = tool_input.get(field)
        if isinstance(value, str) and KEYS_SEGMENT.search(value.replace("\\", "/")):
            return True
    return False


def main():
    try:
        data = json.loads(sys.stdin.read())
        tool_name = data.get("tool_name", "")
        tool_input = data.get("tool_input") or {}
        agent_type = data.get("agent_type")
        if not isinstance(tool_input, dict):
            raise ValueError("tool_input is not an object")
    except Exception as exc:
        # Input we cannot read: block on purpose rather than guess.
        print(f"Blocked by the keys guard: could not read the hook input ({exc}).", file=sys.stderr)
        return 2

    if agent_type in ALLOWED_AGENTS:
        return 0
    if touches_keys(tool_name, tool_input):
        print(BLOCK_MESSAGE, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
