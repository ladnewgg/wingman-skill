#!/usr/bin/env python3
"""Read-only look at the Claude Code sessions of a project.

  run-status.py [project]                      recent sessions
  run-status.py [project] --session ID         main session and recently active sub-agents
      --minutes N   sub-agents active in the last N minutes (default 60; 0 = all)
      --actions N   last actions shown per agent (default 2)

"WORKING" comes from the log: an agent killed in full work keeps it, so check its last activity.

Reads ~/.claude/projects (or $CLAUDE_CONFIG_DIR/projects). The log format is internal
to Claude Code and may change: a missing value is printed as "?".
Actions are cut short, but they can still contain project data: do not publish the output.
"""
import argparse, json, os, re, sys, time
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("project", nargs="?", default=".", type=Path)
ap.add_argument("--session"); ap.add_argument("--minutes", type=int, default=60); ap.add_argument("--actions", type=int, default=2)
a = ap.parse_args()
base = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "projects"
folder = base / re.sub(r"[^A-Za-z0-9]", "-", str(a.project.resolve()))
if not folder.is_dir():
    sys.exit(f"no sessions found for this project: {folder}")


def ago(path):
    m = int((time.time() - path.stat().st_mtime) / 60)
    return "now" if m < 1 else f"{m} min ago" if m < 120 else f"{m // 60} h ago"


def tail(path, size=600_000):
    """Last records of a log, without reading a file of many megabytes."""
    with open(path, "rb") as f:
        f.seek(max(0, path.stat().st_size - size))
        lines = f.read().split(b"\n")
    out = []
    for line in lines:
        try:
            d = json.loads(line)
        except ValueError:
            continue  # first line cut by the seek, or last one being written
        if isinstance(d, dict):
            out.append(d)
    return out


def short(text, n=110):
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[: n - 1] + "…"


def describe(path):
    model = effort = "?"; context = 0; actions = []
    for d in tail(path):
        msg = d.get("message")
        if d.get("type") != "assistant" or not isinstance(msg, dict):
            continue
        if msg.get("model") and msg["model"] != "<synthetic>":
            model = msg["model"]; effort = d.get("effort") or effort
            u = msg.get("usage") or {}
            context = sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        content = msg.get("content")
        for b in content if isinstance(content, list) else []:
            if b.get("type") == "text" and b["text"].strip():
                actions.append("says: " + short(b["text"]))
            elif b.get("type") == "tool_use":
                i = b.get("input") or {}
                actions.append(f"{b.get('name')}: " + short(i.get("description") or i.get("file_path") or i.get("to") or i.get("command") or "", 90))
    return model, effort, context, actions


def show(title, path, extra=""):
    model, effort, context, actions = describe(path)
    print(f"{title}\n    {model}, effort {effort}, context {context // 1000}k, last activity {ago(path)}{extra}")
    for x in actions[-a.actions:] if a.actions else []:
        print("    -", x)


if not a.session:
    for p in sorted(folder.glob("*.jsonl"), key=lambda p: -p.stat().st_mtime)[:8]:
        subs = list((folder / p.stem / "subagents").glob("*.jsonl"))
        first = next((d.get("lastPrompt") for d in reversed(tail(p)) if d.get("type") == "last-prompt"), "")
        print(f"{p.stem}  {ago(p):12} {len(subs):3} sub-agents  {short(first or '', 70)}")
    sys.exit()

found = [p for p in folder.glob("*.jsonl") if p.stem.startswith(a.session)]
if len(found) != 1:
    sys.exit(f"{len(found)} sessions match {a.session}")
main = found[0]
show("MAIN SESSION " + main.stem[:8], main)
names, agents = {}, []
for p in (main.with_suffix("") / "subagents").glob("*.jsonl"):
    try:
        meta = json.loads(p.with_suffix("").with_suffix(".meta.json").read_text())
    except (OSError, ValueError):
        meta = {}
    names[p.stem.removeprefix("agent-")] = meta.get("description") or "?"
    agents.append((p.stat().st_mtime, p, meta))
# "finished" only means that the agent's turn ended: a lead that waits for its workers has it too.
busy = {m.get("parentAgentId") for _, _, m in agents if not m.get("finished")}
grew = True
while grew:  # an agent waits if any descendant still works
    up = {m.get("parentAgentId") for _, p, m in agents if p.stem.removeprefix("agent-") in busy}
    grew = not up <= busy
    busy |= up
done, hidden = [], 0
for mtime, p, meta in sorted(agents, key=lambda x: -x[0]):
    if a.minutes and time.time() - mtime > a.minutes * 60:
        hidden += 1
        continue
    parent = names.get(meta.get("parentAgentId"), "?") if meta.get("parentAgentId") else "main session"
    title = f"{meta.get('agentType', '?')} | {meta.get('description', '?')} (launched by: {parent})"
    if not meta.get("finished"):
        show("\nWORKING  " + title, p)
    elif p.stem.removeprefix("agent-") in busy:
        show("\nWAITING FOR ITS AGENTS  " + title, p)
    else:
        done.append(f"    {title}, {describe(p)[0]}, {ago(p)}")
if done:
    print("\nENDED (can be woken up)", *done, sep="\n")
if hidden:
    print(f"\n{hidden} older sub-agents not shown (--minutes 0 for all)")
