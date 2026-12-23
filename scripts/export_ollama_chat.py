#!/usr/bin/env python3
"""Export a desktop Ollama conversation using only Python's standard library."""

import argparse
import sqlite3
import sys
from pathlib import Path


def export(db, chat_id=None, include_thinking=False):
    # Read-only mode also reads committed messages still in SQLite's WAL file.
    with sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("BEGIN")
        chat = conn.execute(
            """SELECT c.*, MAX(COALESCE(m.updated_at, m.created_at)) AS last_active
               FROM chats c JOIN messages m ON m.chat_id = c.id
               WHERE (? IS NULL OR c.id = ?)
               GROUP BY c.id
               ORDER BY julianday(last_active) DESC, c.created_at DESC, c.id DESC
               LIMIT 1""",
            (chat_id, chat_id),
        ).fetchone()
        if chat is None:
            raise ValueError("No matching chat with messages found.")
        messages = conn.execute(
            "SELECT * FROM messages WHERE chat_id = ? ORDER BY id", (chat["id"],)
        ).fetchall()
        title = " ".join((chat["title"] or "Ollama chat").splitlines())
        models = list(dict.fromkeys(m["model_name"] for m in messages if m["model_name"]))
        lines = [f"# {title}", ""]
        if models:
            lines.extend(["Model: " + ", ".join(f"`{model}`" for model in models), ""])
        lines.extend([f"Chat ID: `{chat['id']}`", "",
                      f"Last active: {chat['last_active']}", ""])
        for message in messages:
            label = message["role"].capitalize()
            lines.extend([f"## {label}", "", message["content"], ""])
            if include_thinking and message["thinking"]:
                lines.extend(["### Thinking", "", message["thinking"], ""])
            attachments = conn.execute(
                "SELECT filename FROM attachments WHERE message_id = ? ORDER BY id",
                (message["id"],),
            ).fetchall()
            for attachment in attachments:
                lines.extend([f"Attachment: {attachment['filename']} (file not exported)", ""])
        return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=Path.home() / "Library/Application Support/Ollama/db.sqlite")
    parser.add_argument("--output", type=Path, default=Path("chats/latest.md"))
    parser.add_argument("--chat-id", help="Export a specific chat instead of the most recently active one")
    parser.add_argument("--include-thinking", action="store_true")
    parser.add_argument("--force", action="store_true", help="Replace an existing output file")
    args = parser.parse_args()
    try:
        markdown = export(args.db.expanduser(), args.chat_id, args.include_thinking)
        output = args.output.expanduser()
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w" if args.force else "x", encoding="utf-8") as handle:
            handle.write(markdown)
    except (OSError, sqlite3.Error, ValueError) as exc:
        parser.exit(1, f"Export failed: {exc}\n")
    print(f"Exported chat to {output}")


if __name__ == "__main__":
    main()
