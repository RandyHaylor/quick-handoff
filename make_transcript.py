#!/usr/bin/env python3
"""Turn a Claude Code session JSONL into a readable markdown transcript.

Usage: python3 make_transcript.py <session.jsonl> <out.md>

Keeps: user messages (incl. pasted content and cross-session messages),
assistant text, tool calls (name + compact input), tool results (truncated).
Drops: thinking blocks, system reminders inside user text are kept verbatim.
"""
import json
import sys

MAX_RESULT = 1500
MAX_INPUT = 1500


def clip(text, limit):
    text = text if isinstance(text, str) else json.dumps(text, ensure_ascii=False)
    return text if len(text) <= limit else text[:limit] + f"\n… [{len(text) - limit} more chars]"


def content_blocks(message):
    content = message.get("content")
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return content if isinstance(content, list) else []


def render_tool_result(block):
    content = block.get("content")
    if isinstance(content, list):
        parts = []
        for item in content:
            if item.get("type") == "text":
                parts.append(item.get("text", ""))
            else:
                parts.append(f"[{item.get('type')}]")
        content = "\n".join(parts)
    return clip(content or "", MAX_RESULT)


def main(src, dst):
    out = [f"# Session transcript: {src.rsplit('/', 1)[-1]}", ""]
    with open(src, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = entry.get("type")
            message = entry.get("message")
            if kind not in ("user", "assistant") or not isinstance(message, dict):
                continue
            stamp = entry.get("timestamp", "")
            for block in content_blocks(message):
                btype = block.get("type")
                if btype == "text" and block.get("text", "").strip():
                    who = "USER" if kind == "user" else "ASSISTANT"
                    out.append(f"## {who} · {stamp}\n\n{block['text'].strip()}\n")
                elif btype == "tool_use":
                    out.append(
                        f"### Tool call: {block.get('name')} · {stamp}\n\n```\n"
                        f"{clip(block.get('input', {}), MAX_INPUT)}\n```\n"
                    )
                elif btype == "tool_result":
                    out.append(f"### Tool result · {stamp}\n\n```\n{render_tool_result(block)}\n```\n")
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
