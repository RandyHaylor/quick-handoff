---
name: quick-handoff
description: Write a handoff document for the current work and environment to a temp folder, then give the user a message to paste into the next agent to start it on that work. Use when the user types /quick-handoff or /handoff, or asks to hand off, pass off, or continue this work in a new session. Also use for a "detailed handoff" (see the Detailed handoff section).
user-invocable: true
allowed-tools: Bash, Write
---

# Quick handoff

1. Write a handoff document to a temp folder. Cover, as they apply to this session:
   - The goal and what the user asked for, in the user's own words where possible.
   - What is done so far, what is in progress, and what is left.
   - The environment: working directory, relevant repo/branch state, services or processes running, and anything the next agent must not disturb.
   - Key files and paths touched, with line references where useful.
   - Decisions already made and constraints the user set, so the next agent does not re-litigate them.
   - Known problems, failures, and open questions.

   Only state what you actually verified in this session. Mark assumptions as assumptions.

2. Compose a single message for the user to paste into the next agent, referencing the
   document by absolute path. For example:

   ```
   Read <absolute path to handoff doc> and continue that work.
   ```

   Do not launch, spawn, or start the next agent yourself. Your job ends at handing the
   user text to paste. Do not wrap the message in a shell command such as `claude "..."`.

3. Reply with the document path, then present that message in a code block under a line
   that tells the user plainly to copy and paste it to the next agent, for example:

   > Copy and paste this to the next agent to pick up the work:

   Nothing else.

# Detailed handoff

Use this instead of the quick handoff when the user asks for a "detailed handoff".

1. **Make a folder for this session** inside the project's existing handoffs folder (ask the
   user where, if none is known), named after the session (e.g. the session's name, or
   `<role>-<n>`). Use a temp folder only if the user names none and none exists.

2. **Copy the session JSONL into it.** The transcript lives at
   `~/.claude/projects/<project-folder-slug>/<session-id>.jsonl`; it's the most recently
   modified `.jsonl` there that matches this session. Copy it, don't move it.

3. **Generate a readable transcript** with this skill's script, into the same folder:

   ```
   python3 -I <this skill's folder>/make_transcript.py <copied.jsonl> <folder>/transcript.md
   ```

   Copy `make_transcript.py` into the handoff folder too, so the folder stands alone.

   **Other harnesses (not Claude Code):** steps 2 and 3 above are written for Claude Code's
   session JSONL. In any other harness, model the same approach on `make_transcript.py` and
   attempt to replicate it: find where that harness stores the session's log or history,
   copy it into the folder, and write an equivalent script that turns it into a readable
   `transcript.md` (user messages, assistant text, tool calls and results, long items cut
   short). Put that script in the folder too. If the harness keeps no session log you can
   reach, say so in `handoff.md` and continue with step 4.

4. **Write `handoff.md`** in the folder: a detailed summary the next agent reads first.
   Verify each current-state fact with a tool call before writing it; mark anything
   unverified as such. Cover:
   - **The files in the folder** and what each is.
   - **Your role and duties:** what you do, what you do not do, and how you work with the
     user (reply format, how decisions are made, what needs the user's approval).
   - **The user's standing rules** given or reinforced this session, in their words where
     possible, with the reason when known.
   - **Other agents** you coordinated (names, repos, which to use, which not to contact).
   - **Work done:** chronological highlights, with PRs, branches, commits and links.
   - **Current state of the work environment:** repo checkouts (branch, head,
     uncommitted files and whether they're intentional), running services and what each was
     built from, how to roll back anything temporary, deployed environments, and other
     relevant files and paths.
   - **Where we left off:** open items, who owns each, and what's waiting on the user.
   - **Lessons:** mistakes made this session, so the next agent doesn't repeat them.

5. **Reply** with the folder path and a short table of its files, then present a paste
   message in a code block as in the quick handoff (step 3 above), pointing at
   `<folder>/handoff.md`.
