# quick-handoff

A one-file agent skill: hand the current session's work off to a fresh agent without
retyping the context.

You type `/quick-handoff`. The agent writes a handoff document covering the goal, the
state of the work, the environment, decisions already made, and open questions — then
hands you a short message to paste into the next agent.

The agent does not launch anything. It gives you text; you decide where it goes.

## What it produces

A handoff document in a temp folder, and a reply like:

> Copy and paste this to the next agent to pick up the work:
>
> ```
> Read /tmp/.../handoff-<topic>.md and continue that work.
> ```

## Install

### Claude Code

Copy `SKILL.md` into a skill directory named `quick-handoff`:

```
mkdir -p ~/.claude/skills/quick-handoff
cp SKILL.md ~/.claude/skills/quick-handoff/SKILL.md
```

Restart your session. Invoke it with `/quick-handoff`.

For a single project instead of globally, use `.claude/skills/quick-handoff/` in the
project root.

### Other agents

`SKILL.md` is YAML frontmatter followed by three numbered steps in plain Markdown. The
frontmatter is Claude Code's skill format — `name`, `description`, `user-invocable`,
`allowed-tools` — but the instructions themselves are generic: write a document, compose
a message, show it to the user. Nothing in the body is Claude-specific.

So for another agent, use whatever that agent's mechanism is and reuse the body:

- **Custom command / prompt file** — drop the body in as the prompt.
- **System prompt or rules file** (`AGENTS.md`, `.cursorrules`, and similar) — paste the
  body under a heading describing when to apply it.
- **No mechanism at all** — paste the body into the chat when you want a handoff.

The frontmatter is inert to agents that do not read it; delete it if it gets in the way.

## Why

Context runs out, sessions end, and machines change. Re-explaining a half-finished task to
a new agent is slow and lossy. This makes the handoff one keystroke and keeps it honest —
the skill tells the agent to mark assumptions as assumptions and to record only what it
actually verified.

## Customize

`SKILL.md` is short on purpose. Edit the bullet list in step 1 to change what goes into
the document, and edit step 2 if you want a different paste message.

## License

MIT
