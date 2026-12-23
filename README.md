# quick-handoff

An agent skill: hand the current session's work off to a fresh agent without retyping the
context.

It has two modes:

- **Quick handoff** (`/quick-handoff`): the agent writes one handoff document to a temp
  folder, then gives you a short message to paste into the next agent.
- **Detailed handoff** (ask for a "detailed handoff"): the agent builds a self-contained
  handoff folder with a copy of the session transcript, a readable version of it, and a
  detailed `handoff.md`.

Either way, the agent does not launch anything. It gives you text; you decide where it goes.

## Quick handoff

The document covers the goal (in your words where possible), what's done and what's left,
the environment, key files, decisions already made, and open questions. The agent records
only what it verified and marks assumptions as assumptions.

You get a reply like:

> Copy and paste this to the next agent to pick up the work:
>
> ```
> Read /tmp/.../handoff-<topic>.md and continue that work.
> ```

## Detailed handoff

The agent makes a folder for the session inside the project's handoffs folder (it asks you
where if it doesn't know), and puts in it:

| File | What it is |
| --- | --- |
| `<session-id>.jsonl` | A copy of the raw Claude Code session transcript |
| `transcript.md` | A readable version, made by `make_transcript.py` |
| `make_transcript.py` | The script, copied in so the folder stands alone |
| `handoff.md` | The detailed summary the next agent reads first |

`handoff.md` covers the agent's role and duties, your standing rules, other agents it
coordinated, work done, the current state of the environment, where things were left, and
lessons from mistakes made in the session.

The reply gives the folder path, a table of its files, and a paste message pointing at
`handoff.md`.

### make_transcript.py

Turns a Claude Code session JSONL into readable Markdown: user messages, assistant text,
tool calls and tool results (long inputs and results are cut at 1,500 characters).
Thinking blocks are dropped. Python 3 standard library only.

```
python3 -I make_transcript.py <session.jsonl> <out.md>
```

## Install

### Claude Code

Clone the repo as a skill folder:

```
git clone git@github.com:RandyHaylor/quick-handoff.git ~/.claude/skills/quick-handoff
```

Restart your session. Invoke it with `/quick-handoff`, or ask for a detailed handoff.

For a single project instead of globally, clone into `.claude/skills/quick-handoff/` in the
project root.

### Optional: `/detailed-handoff` command

To get a separate `/detailed-handoff` command, run:

```
python3 ~/.claude/skills/quick-handoff/detailed_handoff_skill.py install
```

This creates a `detailed-handoff` folder next to `quick-handoff`, holding a `SKILL.md` that
tells the agent to follow quick-handoff's detailed handoff instructions. It writes a plain
file, not a symlink, so it works on any platform (use `python` instead of `python3` on
Windows if needed). Restart your session to pick it up.

To remove it:

```
python3 ~/.claude/skills/quick-handoff/detailed_handoff_skill.py uninstall
```

### Other agents

`SKILL.md` is YAML frontmatter followed by plain Markdown steps. The frontmatter is Claude
Code's skill format (`name`, `description`, `user-invocable`, `allowed-tools`). The quick
handoff steps are generic: write a document, compose a message, show it to the user.
The detailed handoff's transcript steps are written for Claude Code's session JSONL files.
In another harness, the skill tells the agent to model the same approach on
`make_transcript.py`: find that harness's session log, copy it, and write an equivalent
converter to a readable transcript. If there's no reachable log, the handoff says so.

For another agent, reuse the body through that agent's mechanism:

- **Custom command / prompt file:** drop the body in as the prompt.
- **System prompt or rules file** (`AGENTS.md`, `.cursorrules`, and similar): paste the
  body under a heading describing when to apply it.
- **No mechanism at all:** paste the body into the chat when you want a handoff.

The frontmatter is inert to agents that don't read it; delete it if it gets in the way.

## Why

Context runs out, sessions end, and machines change. Re-explaining a half-finished task to a
new agent is slow and lossy. This makes the handoff one step and keeps it honest: the skill
tells the agent to mark assumptions as assumptions and to record only what it verified.

## Customize

Edit the bullet lists in `SKILL.md` to change what goes into each document, and the reply
steps if you want a different paste message.

## License

MIT
