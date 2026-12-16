#!/usr/bin/env python3
"""Render a session export (sessions/*.json) to readable Markdown.

Usage: python3 tools/render_session.py sessions/2026-12-15_paper-thread.json
Writes the .md next to the .json. Progress events (kind=status/activity)
are shown as compact quoted blocks so the prose stays readable.
"""
import json
import sys
from pathlib import Path


def render(path: Path) -> Path:
    data = json.loads(path.read_text(encoding="utf-8"))
    exp = data.get("export", {})
    out = [f"# {exp.get('source', path.stem)}", ""]
    if exp.get("note"):
        out += [f"_{exp['note']}_", ""]
    out += [f"Exported: {exp.get('exported_at', '?')}", "", "---", ""]
    for m in data["messages"]:
        kind = m.get("kind")
        head = f"**{m['author']}** · {m['created_at']}"
        if kind in ("status", "activity", "onboarding"):
            body = m["body"].replace("\n", "\n> ")
            out += [f"> _{kind}_ · {head}", ">", f"> {body}", ""]
            continue
        out += [f"### {head}", ""]
        if m.get("note"):
            out += [f"_{m['note']}_", ""]
        out += [m["body"], ""]
        if m.get("attachments"):
            out += ["Attachments: " + ", ".join(f"`{a}`" for a in m["attachments"]), ""]
        out += ["---", ""]
    md = path.with_suffix(".md")
    md.write_text("\n".join(out), encoding="utf-8")
    return md


if __name__ == "__main__":
    for arg in sys.argv[1:] or sorted(str(p) for p in Path("sessions").glob("*.json")):
        print(render(Path(arg)))
