# Hire a manager

You'll need Python 3.8+ on macOS or Linux. From the root of this repo, install the [shared script](wtf.py).

```sh
mkdir -p "$HOME/.local/share/wtf-hook"
cp wtf.py "$HOME/.local/share/wtf-hook/wtf.py"
```

Pick your agent. If the destination already exists, **merge the three event entries** into its `hooks` object. Keep any existing handlers in each array.

| Agent | Copy from | Default destination |
| --- | --- | --- |
| Codex | [codex/hooks.json](codex/hooks.json) | `~/.codex/hooks.json` |
| Claude Code | [claude-code/settings.json](claude-code/settings.json) | `~/.claude/settings.json` |

Start a fresh session and check `/hooks`. In Codex, review and trust the commands. See the hook references for [Codex](https://developers.openai.com/codex/hooks) and [Claude Code](https://code.claude.com/docs/en/hooks).

## When do I get yelled at?

Start at 2:57 PM. A tool finishes at 3:04 PM. That's when the agent gets the message. The next one can arrive at 4 PM. No cron daemon, no wake-ups, no backlog.

The first prompt anchors the session. Later corrections still apply. Start a new session when you switch tasks.

The script caches the first prompt and the last clock hour under `~/.cache/wtf-hook/` in a private file per session. For prompts over 2,000 characters it keeps the first and last 1,000. `SessionEnd` removes the file. A crash can leave it behind.

To uninstall, remove the three WTF hook entries from your settings.
