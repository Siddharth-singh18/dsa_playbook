#!/usr/bin/env python3
"""Local-first DSA notebook. Python 3.9+, standard library only."""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "arrays": "01-Arrays", "strings": "02-Strings",
    "binary-search": "03-Binary-Search", "linked-list": "04-Linked-List",
    "stack-queue": "05-Stack-and-Queue", "recursion": "06-Recursion-and-Backtracking",
    "trees": "07-Trees", "heaps": "08-Heaps", "graphs": "09-Graphs",
    "dp": "10-Dynamic-Programming", "greedy": "11-Greedy", "tries": "12-Tries",
    "bits": "13-Bit-Manipulation", "math": "14-Maths",
    "range-queries": "15-Range-Queries", "sorting": "16-Sorting"
}
DIFFICULTY = ("easy", "medium", "hard", "unrated")
METHODS = ("independent", "hint", "editorial", "unsolved")
CONFIDENCE = ("low", "medium", "high", "unrated")
STEPS = (1, 2, 4, 8, 15)  # intervals from actual successful review
MARKER_START = "<!-- STATS:START -->"
MARKER_END = "<!-- STATS:END -->"

def today():
    return dt.date.today()

def iso(value):
    return dt.date.fromisoformat(value)

def slug(value):
    result = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip()).strip("-")
    if not result:
        raise ValueError("Name/ID must include letters or digits.")
    return result

def key(platform, number):
    p = slug(platform).lower()
    if p in ("lc", "leetcode"):
        if not number.isdigit() or int(number) < 1:
            raise ValueError("LeetCode ID must be a positive integer.")
        return f"lc-{int(number)}"
    return f"{p}-{slug(number).lower()}"

def md(s):
    return str(s).replace("\\", "\\\\").replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").replace("<", "&lt;").replace(">", "&gt;").replace("\n", " ").replace("\r", " ")

def load_all():
    records = []
    seen = set()
    for topic, folder in TOPICS.items():
        for loc in sorted((ROOT / folder / "problems").glob("*/problem.json")):
            m = json.loads(loc.read_text(encoding="utf-8"))
            validate(m, topic, loc)
            if m["key"] in seen:
                raise ValueError(f"Duplicate key: {m['key']}")
            seen.add(m["key"])
            records.append((m, loc))
    return records

def validate(m, topic, loc):
    expected = key(m["platform"], m["id"])
    if m["key"] != expected or m["topic"] != topic:
        raise ValueError(f"Key/topic mismatch: {loc}")
    if not m["name"].strip() or m["difficulty"] not in DIFFICULTY or m["method"] not in METHODS or m["confidence"] not in CONFIDENCE:
        raise ValueError(f"Invalid metadata: {loc}")
    if not isinstance(m["patterns"], list) or not all(isinstance(p, str) and p.strip() for p in m["patterns"]):
        raise ValueError(f"Invalid patterns: {loc}")
    if m["status"] not in ("draft", "solved") or m["status"] == "solved" and m["method"] == "unsolved":
        raise ValueError(f"Invalid status/method: {loc}")
    if m["status"] == "solved":
        iso(m["solved_on"]); iso(m["next_review"])
    elif m["solved_on"] or m["next_review"] or m["method"] != "unsolved":
        raise ValueError(f"Draft has solved metadata: {loc}")
    if type(m["review_stage"]) is not int or not 0 <= m["review_stage"] <= len(STEPS):
        raise ValueError(f"Invalid review stage: {loc}")
    if not all((loc.parent / f).is_file() for f in ("solution.cpp", "solution.md")):
        raise ValueError(f"Missing solution files: {loc.parent}")

def save(m, loc):
    loc.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def find(problem):
    for m, loc in load_all():
        if m["key"] == problem.lower():
            return m, loc
    raise ValueError(f"Unknown problem key: {problem}. Run list.")

def add(a):
    k = key(a.platform, a.id)
    if any(m["key"] == k for m, _ in load_all()):
        raise ValueError(f"{k} already exists. No files overwritten.")
    platform = k.split("-")[0] if a.platform.lower() in ("lc", "leetcode") else slug(a.platform).lower()
    number = str(int(a.id)) if platform == "lc" else a.id
    name = a.name.strip()
    prefix = f"{int(number):04d}" if platform == "lc" else f"{platform.upper()}-{slug(number)}"
    folder = ROOT / TOPICS[a.topic] / "problems" / f"{prefix}-{slug(name)}"
    m = dict(key=k, platform=platform, id=number, name=name, topic=a.topic,
             difficulty=a.difficulty, url=a.url, patterns=a.pattern or [], status="draft",
             method="unsolved", confidence="unrated", solved_on=None, review_stage=0, next_review=None)
    folder.mkdir(parents=True, exist_ok=False)
    values = {"NAME": name, "KEY": k, "DIFFICULTY": a.difficulty.title(),
              "TOPIC": TOPICS[a.topic], "URL": a.url or "(add official link)",
              "PATTERNS": ", ".join(m["patterns"]) or "TBD"}
    for file in ("solution.md", "solution.cpp"):
        content = (ROOT / "templates" / file).read_text(encoding="utf-8")
        for label, value in values.items():
            if file.endswith(".cpp"):
                value = value.replace("\n", " ").replace("\r", " ").replace("*/", "* /")
            else:
                value = md(value)
            content = content.replace("{{" + label + "}}", value)
        (folder / file).write_text(content, encoding="utf-8")
    save(m, folder / "problem.json")
    refresh()
    print(f"Created {folder.relative_to(ROOT)} ({k})")

def solve(a):
    m, loc = find(a.key)
    if m["status"] == "solved":
        raise ValueError("Already solved; use revise for another attempt.")
    day = iso(a.date) if a.date else today()
    m.update(status="solved", method=a.method, confidence=a.confidence,
             solved_on=day.isoformat(), review_stage=0,
             next_review=(day + dt.timedelta(days=STEPS[0])).isoformat())
    if a.pattern is not None:
        m["patterns"] = a.pattern
    save(m, loc)
    refresh()
    print(f"Marked {m['key']} solved; next review {m['next_review']}.")

def revise(a):
    m, loc = find(a.key)
    if m["status"] != "solved":
        raise ValueError("Mark problem solved first.")
    day = iso(a.date) if a.date else today()
    if day < iso(m["solved_on"]):
        raise ValueError("Review cannot predate first solve.")
    stage = min(m["review_stage"] + 1, len(STEPS)) if a.result == "pass" else 0
    delay = STEPS[min(stage, len(STEPS)-1)]
    m.update(review_stage=stage, confidence=a.confidence,
             next_review=(day + dt.timedelta(days=delay)).isoformat())
    save(m, loc)
    refresh()
    print(f"Next review: {m['next_review']} (stage {stage})")

def row_link(m, loc):
    return f"[{md(m['name'])}]({(loc.parent/'solution.md').relative_to(ROOT).as_posix()})"

def docs(records):
    solved = [(m,loc) for m,loc in records if m["status"] == "solved"]
    independent = sum(m["method"] == "independent" for m,_ in solved)
    overview = f"**Solved:** {len(solved)} · **Independent:** {independent} · **Drafts:** {len(records)-len(solved)}\n\n"
    overview += "| Topic | Solved | Drafts |\n|---|---:|---:|\n"
    for t,f in TOPICS.items():
        n = sum(m["topic"] == t for m,_ in solved)
        d = sum(m["topic"] == t and m["status"] == "draft" for m,_ in records)
        overview += f"| [{f[3:]}]({f}/notes.md) | {n} | {d} |\n"
    if any(m.get("demo") for m,_ in records):
        overview += "\nThe included Coin Change demo is classified as editorial, not an independent achievement. Remove it if you want a zero-start tracker.\n"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if readme.count(MARKER_START) != 1 or readme.count(MARKER_END) != 1:
        raise ValueError("README must contain exactly one pair of stats markers.")
    before, tail = readme.split(MARKER_START)
    _, after = tail.split(MARKER_END)
    progress = "# Progress\n\n_Generated from problem.json files. Do not edit this file manually._\n\n" + overview
    progress += "\n## Difficulty totals (solved)\n\n"
    for level in DIFFICULTY:
        progress += f"- {level.title()}: {sum(m['difficulty']==level for m,_ in solved)}\n"
    progress += "\n## All problems\n\n| Problem | Key | Difficulty | Status | Method | Confidence |\n|---|---|---|---|---|---|\n"
    for m,loc in sorted(records, key=lambda r: (r[0]["topic"], r[0]["key"])):
        progress += f"| {row_link(m,loc)} | {m['key']} | {m['difficulty']} | {m['status']} | {m['method']} | {m['confidence']} |\n"
    progress += "\n## Pattern index\n\n| Pattern | Solved | Problems (including drafts) |\n|---|---:|---|\n"
    patterns = sorted({pat for m,_ in records for pat in m["patterns"]}, key=str.casefold)
    for pat in patterns:
        matching = [(m,loc) for m,loc in records if pat in m["patterns"]]
        links = ", ".join(row_link(m,loc) for m,loc in matching)
        progress += f"| {md(pat)} | {sum(m['status']=='solved' for m,_ in matching)} | {links} |\n"
    revision = "# Revision queue\n\n_Generated from problem.json. Run `python3 scripts/playbook.py due` for today's due items._\n\n"
    revision += "After initial solve: review after 1 day. Successful reviews advance by 2, 4, 8, then 15 days; a failed review resets to 1 day. Intervals run from the actual review date.\n\n"
    revision += "| Next review | Problem | Stage | Confidence |\n|---|---|---:|---|\n"
    for m,loc in sorted(solved, key=lambda r: (r[0]["next_review"],r[0]["key"])):
        revision += f"| {m['next_review']} | {row_link(m,loc)} | {m['review_stage']} | {m['confidence']} |\n"
    return {"README.md": before+MARKER_START+"\n\n"+overview+"\n"+MARKER_END+after,
            "PROGRESS.md": progress, "REVISION.md": revision}

def refresh(check=False):
    records = load_all()
    changed = []
    for name, content in docs(records).items():
        path = ROOT / name
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            changed.append(name)
            if not check:
                path.write_text(content, encoding="utf-8")
    if check and changed:
        raise ValueError("Generated files stale: " + ", ".join(changed) + ". Run refresh.")
    return records

def show(a):
    for m,_ in load_all():
        if a.command == "due" and (m["status"] != "solved" or iso(m["next_review"]) > (iso(a.date) if a.date else today())):
            continue
        if a.command == "list" and a.topic and m["topic"] != a.topic:
            continue
        print(f"{m['key']:16} {m['status']:7} {m['difficulty']:8} {m['name']} (review: {m['next_review'] or '-'})")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    q = sub.add_parser("add", help="Create a question folder")
    q.add_argument("--topic", required=True, choices=TOPICS)
    q.add_argument("--platform", default="lc")
    q.add_argument("--id", required=True)
    q.add_argument("--name", required=True)
    q.add_argument("--difficulty", choices=DIFFICULTY, default="unrated")
    q.add_argument("--pattern", action="append", help="Repeat to add multiple patterns")
    q.add_argument("--url", default="")
    q.set_defaults(fn=add)
    q = sub.add_parser("solve", help="Record first completed solution")
    q.add_argument("key")
    q.add_argument("--method", required=True, choices=METHODS[:-1])
    q.add_argument("--confidence", default="medium", choices=CONFIDENCE)
    q.add_argument("--date", help="YYYY-MM-DD; default today")
    q.add_argument("--pattern", action="append")
    q.set_defaults(fn=solve)
    q = sub.add_parser("revise", help="Record a reattempt")
    q.add_argument("key")
    q.add_argument("--result", choices=("pass","fail"), required=True)
    q.add_argument("--confidence", choices=CONFIDENCE, required=True)
    q.add_argument("--date", help="YYYY-MM-DD; default today")
    q.set_defaults(fn=revise)
    q = sub.add_parser("list")
    q.add_argument("--topic", choices=TOPICS)
    q.set_defaults(fn=show)
    q = sub.add_parser("due")
    q.add_argument("--date", help="Check on a specific date")
    q.set_defaults(fn=show)
    sub.add_parser("refresh", help="Regenerate README/progress/revision").set_defaults(fn=lambda _: refresh())
    sub.add_parser("check", help="Validate metadata and generated files").set_defaults(fn=lambda _: refresh(check=True))
    sub.add_parser("stats", help="Print current totals").set_defaults(fn=lambda _: print(docs(load_all())["PROGRESS.md"]))
    a = p.parse_args()
    try:
        a.fn(a)
    except (ValueError, OSError, KeyError, TypeError) as e:
        p.exit(1, f"Error: {e}\n")

if __name__ == "__main__":
    main()
