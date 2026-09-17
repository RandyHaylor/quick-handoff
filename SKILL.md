---
name: quick-handoff
description: Write a handoff document for the current work and environment to a temp folder, then give the user a message to paste into the next agent to start it on that work. Use when the user types /quick-handoff or /handoff, or asks to hand off, pass off, or continue this work in a new session.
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
