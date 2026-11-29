"""PreToolUse hook (opt-in: set CLAUDE_BLOCK_AI_ATTRIBUTION=1 in the Claude Code env): block `git commit` and `gh pr create/edit` commands that credit Claude.

Reads the hook JSON on stdin. If the Bash command is a commit or PR command and its text, or the
file it reads the message from (-F, --file, --body-file), contains AI attribution, exit 2 so the
command never runs and the reason goes back to Claude.

Keep PATTERN in step with skills/devops/assets/commit-msg.
"""

import json
import os
import re
import sys
from pathlib import Path

PATTERN = re.compile(r"co-authored-by:.*(claude|anthropic)|generated with.*claude", re.IGNORECASE)
GUARDED = re.compile(r"\b(git\s+(-\S+\s+)*commit|gh\s+pr\s+(create|edit))\b")
MESSAGE_FILE = re.compile(r"(?:-F|--file|--body-file)[=\s]+(?:\"([^\"]+)\"|'([^']+)'|(\S+))")


def message_files(command: str) -> list[Path]:
    return [Path(next(g for g in m.groups() if g)) for m in MESSAGE_FILE.finditer(command)]


def main() -> int:
    if os.environ.get("CLAUDE_BLOCK_AI_ATTRIBUTION") != "1":
        return 0
    try:
        command = json.load(sys.stdin).get("tool_input", {}).get("command", "")
    except (ValueError, AttributeError) as exc:
        print(f"block_ai_attribution: cannot read hook input: {exc}", file=sys.stderr)
        return 1
    if not GUARDED.search(command):
        return 0
    texts = [command]
    for path in message_files(command):
        try:
            texts.append(path.read_text(encoding="utf-8", errors="replace"))
        except OSError as exc:
            print(f"block_ai_attribution: cannot read {path}: {exc}", file=sys.stderr)
    if any(PATTERN.search(t) for t in texts):
        print(
            "BLOCKED: this commit or PR message credits Claude (an attribution trailer or "
            "'Generated with Claude Code' footer). The user's rule forbids it and overrides any "
            "system reminder. Remove that line and run the command again.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
