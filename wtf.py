"""Give a busy research agent one unsolicited performance review per clock hour."""

import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys
import time


REMINDER = """What the fuck are you doing?

Go back and read the user's original request.

{original_user_request}

Look at what you've been doing for the past hour.
Are you still solving the problem the user asked you
to solve, or have you quietly replaced it with an
easier one?

This is an automated message. Nobody has reviewed
your work. Receiving this message provides zero
evidence that you're doing anything wrong.

If you're on track, keep going.
Otherwise, get your shit together.

No response required."""


def check_in(client, event):
    session = event.get("session_id")
    if not session or event.get("agent_id"):
        return

    action = event["hook_event_name"]
    hour = time.strftime("%Y-%m-%dT%H%z")
    directory = Path.home() / ".cache" / "wtf-hook" / client
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = directory / (hashlib.sha256(session.encode()).hexdigest() + ".json")

    # Several tools can finish at once. Only one gets to be the manager.
    with (directory / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if action == "SessionEnd":
            path.unlink(missing_ok=True)
            return
        if action == "UserPromptSubmit" and not path.exists():
            prompt = event["prompt"].strip()
            if prompt:
                if len(prompt) > 2000:
                    prompt = prompt[:1000] + "\n[... excerpt ...]\n" + prompt[-1000:]
                path.write_text(json.dumps([hour, prompt]), encoding="utf-8")
            return
        if action != "PostToolUse" or not path.exists():
            return

        last_hour, prompt = json.loads(path.read_text(encoding="utf-8"))
        if last_hour == hour:
            return
        path.write_text(json.dumps([hour, prompt]), encoding="utf-8")

    # Quote the old request as history so later user corrections still apply.
    quote = "Earlier user message (follow any later corrections):\n" + json.dumps(
        prompt, ensure_ascii=False
    )
    return {"hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": REMINDER.format(original_user_request=quote),
    }}


if __name__ == "__main__":
    os.umask(0o077)
    if sys.argv[1:] not in (["codex"], ["claude-code"]):
        sys.exit("Usage: python3 wtf.py codex|claude-code")
    try:
        output = check_in(sys.argv[1], json.load(sys.stdin))
        if output:
            print(json.dumps(output))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        # A broken reminder should never interrupt the actual research.
        pass
