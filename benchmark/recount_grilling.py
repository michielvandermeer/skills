"""Count how grilling sessions use Explorers, from the Claude Code session logs, to compare with the baseline in ADR-0027.

A grilling session is a main session log in which the user typed the grill-with-docs command. An Explorer is a
sub-agent of type skills:explorer, Explore or general-purpose that the main session sent. Prints three figures:
the Explorers' median share of a session's tokens (by the largest context each agent reached, and by summed
tokens), the sessions with a Round (a "## Round <n>" message) between an Explorer's dispatch and its result (for a
background Explorer, its task notification), and the sessions where the main session read a file that is not
Markdown, outside the plugin cache and the agent memory folder.
A log root is a Claude Code project folder, or a folder of them; the default is every project under ~/.claude/projects.
Reads <project>/<session>.jsonl, <project>/<session>/subagents/agent-*.meta.json and the agent-*.jsonl next to
them. Writes nothing. Prints counts and percentages, never log text.
Usage: python benchmark/recount_grilling.py [--since YYYY-MM-DD] [log-root ...]"""
import json
import re
import shlex
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

from metrics import _add_call, _lines, _text, _time

DEFAULT_ROOT = Path.home() / ".claude" / "projects"
EXPLORER_TYPES = ("skills:explorer", "Explore", "general-purpose")
DISPATCH_TOOLS = ("Agent", "Task")
PRINTERS = ("cat", "head", "tail", "sed")
GRILL_RE = re.compile(r"<command-name>/?(?:[\w-]+:)?grill-with-docs</command-name>")
ROUND_RE = re.compile(r"^## Round \d+", re.M)
NOT_CODE_RE = re.compile(r"\.md$|(^|/)\.claude/(plugins/|projects/[^/]+/memory/)")
NOTIFIED_RE = re.compile(r"<tool-use-id>([^<]+)</tool-use-id>")
SEGMENT_SPLIT_RE = re.compile(r"\|\||&&|[|;\n]")
REDIRECT_RE = re.compile(r"\d?[<>]")


def _printed_files(command):
    """The file arguments of every cat, head, tail and sed -n in a shell command."""
    files = []
    for segment in SEGMENT_SPLIT_RE.split(command):
        try:
            words = shlex.split(segment)
        except ValueError:
            continue
        if not words or words[0] not in PRINTERS or (words[0] == "sed" and "-n" not in words):
            continue
        tool, args = words[0], iter(words[1:])
        script_pending = tool == "sed"
        for word in args:
            if REDIRECT_RE.match(word):
                break
            if tool in ("head", "tail") and word in ("-n", "-c"):
                next(args, None)
            elif word.startswith("-"):
                continue
            elif script_pending:
                script_pending = False
            else:
                files.append(word)
    return files


def _is_code(path):
    return bool(path) and not NOT_CODE_RE.search(path.replace("\\", "/"))


def _reads_code(block):
    tool_input = block.get("input", {})
    if block.get("name") == "Read":
        return _is_code(tool_input.get("file_path"))
    if block.get("name") == "Bash":
        return any(_is_code(path) for path in _printed_files(str(tool_input.get("command", ""))))
    return False


def _tokens(path):
    """(summed tokens, largest context) of one log, a streamed message counted once."""
    calls = {}
    for record in _lines(path):
        message = record.get("message")
        if record.get("type") == "assistant" and isinstance(message, dict) and message.get("usage") \
                and message.get("model") != "<synthetic>":
            _add_call(calls, record, message, message["usage"], "", "")
    contexts = [c["input"] + c["cache_write_5m"] + c["cache_write_1h"] + c["cache_read"] for c in calls.values()]
    return sum(contexts) + sum(c["output"] for c in calls.values()), max(contexts, default=0)


def read_main(path):
    """One main log reduced to the facts the counts need: when it began, whether the command was typed, the
    Agent calls it sent, which of them were open at a Round, and whether it read code. No text is kept.
    A foreground call ends at its tool result. A background call's first result only says it launched, so it
    ends at its task notification, the later user record that names its id; a background call that gets no
    notification ends at the launch result."""
    first_ts, grilling, read_code = None, False, False
    dispatched, open_calls, open_at_round = set(), set(), set()
    records = list(_lines(path))
    notified = {tool_use_id for record in records if record.get("type") == "user" and isinstance(record.get("message"), dict)
                for tool_use_id in NOTIFIED_RE.findall(_text(record["message"]))}
    background = set()
    for record in records:
        if first_ts is None and record.get("timestamp"):
            first_ts = _time(record["timestamp"])
        message = record.get("message") if isinstance(record.get("message"), dict) else {}
        if record.get("type") == "user":
            grilling = grilling or bool(GRILL_RE.search(_text(message)))
            open_calls -= set(NOTIFIED_RE.findall(_text(message)))
        content = message.get("content")
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if record.get("type") == "user" and block.get("type") == "tool_result":
                if block.get("tool_use_id") not in background & notified:
                    open_calls.discard(block.get("tool_use_id"))
            elif record.get("type") != "assistant":
                continue
            elif block.get("type") == "text" and ROUND_RE.search(block.get("text", "")):
                open_at_round |= open_calls
            elif block.get("type") == "tool_use" and block.get("name") in DISPATCH_TOOLS:
                dispatched.add(block.get("id"))
                if block.get("input", {}).get("run_in_background"):
                    background.add(block.get("id"))
                open_calls.add(block.get("id"))
            elif block.get("type") == "tool_use":
                read_code = read_code or _reads_code(block)
    return {"first_ts": first_ts or 0, "grilling": grilling, "dispatched": dispatched,
            "open_at_round": open_at_round, "read_code": read_code}


def _explorer_logs(path, dispatched):
    """{tool-use id: log path} of the Explorers the main session sent, from the meta file next to each sub-agent log."""
    logs = {}
    for meta_path in sorted(path.with_suffix("").glob("subagents/agent-*.meta.json")):
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if meta.get("agentType") in EXPLORER_TYPES and meta.get("toolUseId") in dispatched:
            logs[meta["toolUseId"]] = meta_path.with_name(meta_path.name.removesuffix(".meta.json") + ".jsonl")
    return logs


def read_sessions(roots, since=0):
    """One record per grilling session under the roots whose first record is at or after since (a UTC timestamp)."""
    sessions = []
    for root in roots:
        for path in sorted({*Path(root).glob("*.jsonl"), *Path(root).glob("*/*.jsonl")}):
            main = read_main(path)
            if not main["grilling"] or main["first_ts"] < since:
                continue
            explorers = _explorer_logs(path, main["dispatched"])
            sessions.append({"main": _tokens(path), "explorers": [_tokens(log) for log in explorers.values()],
                             "round_while_explorer": bool(main["open_at_round"] & explorers.keys()),
                             "read_code": main["read_code"]})
    return sessions


def _median_share(sessions, kind):
    """The median over sessions of the Explorers' tokens over their tokens plus the main session's; kind 0 is summed, 1 largest."""
    shares = []
    for session in sessions:
        explorers = sum(tokens[kind] for tokens in session["explorers"])
        total = explorers + session["main"][kind]
        shares.append(explorers / total if total else 0)
    return statistics.median(shares) if shares else 0


def count(sessions):
    """The three figures for a list of session records; a pure function."""
    return {"sessions": len(sessions),
            "share_largest": _median_share(sessions, 1), "share_summed": _median_share(sessions, 0),
            "round_while_explorer": sum(s["round_while_explorer"] for s in sessions),
            "read_code": sum(s["read_code"] for s in sessions)}


def _rate(x, n):
    return f"{x}/{n} ({x / n:.0%})" if n else f"{x}/{n} (0%)"


def report(counts):
    n = counts["sessions"]
    return "\n".join([f"grilling sessions {n}",
                      f"explorer share of tokens, median: {counts['share_largest']:.0%} by largest context, "
                      f"{counts['share_summed']:.0%} by summed tokens",
                      f"sessions with a Round while an Explorer ran: {_rate(counts['round_while_explorer'], n)}",
                      f"sessions where the main session read code: {_rate(counts['read_code'], n)}"])


def main(argv):
    since, roots, args = 0, [], iter(argv)
    for arg in args:
        if arg == "--since":
            try:
                since = datetime.strptime(next(args), "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()
            except (StopIteration, ValueError):
                sys.exit(__doc__)
        elif arg.startswith("--"):
            sys.exit(__doc__)
        else:
            roots.append(arg)
    print(report(count(read_sessions(roots or [DEFAULT_ROOT], since))))


if __name__ == "__main__":
    main(sys.argv[1:])
