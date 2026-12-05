#!/usr/bin/env python3
"""Skill part selector: tells an agent which references to load for a task.

Usage:
  python3 route.py "build a SaaS billing settings page"        # rank references
  python3 route.py "task text" --detect ./my-project           # also detect tech stack
  python3 route.py --detect ./my-project                       # stack detection only
  python3 route.py "task text" --max 3 --budget 900            # limit modules / lines
  python3 route.py --list                                      # list all references
  python3 route.py "task text" --json                          # machine-readable

Standard library only. Reads references/index.json next to this skill.
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

MODE_WORDS = {
    "review": ["review", "audit", "critique", "what's wrong", "whats wrong", "evaluate", "check", "test", "qa", "verify", "assess"],
    "redesign": ["redesign", "revamp", "improve", "generic", "bland", "soulless", "slop", "refresh", "rebrand", "looks cheap", "unprofessional", "makeover", "modernize", "modernise"],
    "fix": ["fix", "bug", "broken", "overflow", "misaligned", "not working", "tweak", "adjust", "small change"],
    "build": ["build", "create", "make", "design", "implement", "generate", "add", "develop", "write", "prototype", "mockup", "scaffold"],
}


def load_index():
    with open(os.path.join(ROOT, "references", "index.json"), encoding="utf-8") as f:
        return json.load(f)


def line_count(rel):
    try:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            return sum(1 for _ in f)
    except OSError:
        return 0


def tokens(text):
    return re.sub(r"[^a-z0-9+#./' -]", " ", text.lower())


def detect_mode(text):
    t = tokens(text)
    scores = {m: sum(1 for w in ws if w in t) for m, ws in MODE_WORDS.items()}
    best = max(scores, key=lambda m: scores[m])
    return best if scores[best] else "build"


def score_modules(text, idx):
    t = " " + tokens(text) + " "
    out = []
    for m in idx["modules"]:
        s = 0.0
        hits = []
        for kw in m["keywords"]:
            k = kw.lower()
            pat = r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])"
            if re.search(pat, t):
                w = 1.0 + 0.5 * (len(k.split()) - 1)
                s += w
                hits.append(kw)
        if s:
            out.append((s, m, hits))
    out.sort(key=lambda x: -x[0])
    return out


def detect_stack(path):
    idx = load_index()
    found = []
    path = os.path.abspath(path)
    pkg = os.path.join(path, "package.json")
    if os.path.isfile(pkg):
        try:
            data = json.load(open(pkg, encoding="utf-8"))
            deps = {}
            for k in ("dependencies", "devDependencies", "peerDependencies"):
                deps.update(data.get(k, {}))
            for name, label in idx["stack_signals"]["package.json"].items():
                if name in deps:
                    found.append(label)
        except Exception:
            pass
    for fname, label in idx["stack_signals"]["files"].items():
        if os.path.exists(os.path.join(path, fname)):
            found.append(label)
    try:
        names = os.listdir(path)
    except OSError:
        names = []
    if any(n.endswith(".xcodeproj") for n in names):
        found.append("Xcode project (SwiftUI/UIKit)")
    if any(n.endswith(".csproj") for n in names):
        found.append(".NET project")
    # tailwind v4 detection in css
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", ".next", "vendor"}]
        depth = root[len(path):].count(os.sep)
        if depth > 3:
            dirs[:] = []
        for f in files:
            if f.endswith(".css"):
                try:
                    if "@theme" in open(os.path.join(root, f), encoding="utf-8", errors="ignore").read(20000):
                        found.append("Tailwind v4 (@theme)")
                except OSError:
                    pass
    seen, uniq = set(), []
    for f in found:
        if f not in seen:
            seen.add(f)
            uniq.append(f)
    return uniq or ["plain HTML/CSS/JS (no framework detected)"]


def main(argv):
    args = argv[1:]
    if "--list" in args:
        idx = load_index()
        for m in idx["modules"]:
            print(f"{m['id']:26} {line_count(m['file']):4} lines  {m['title']}")
        return 0
    opts = {"--detect": None, "--max": 4, "--budget": 1400}
    text_parts, i = [], 0
    while i < len(args):
        a = args[i]
        if a in ("--detect", "--max", "--budget"):
            if i + 1 < len(args):
                opts[a] = args[i + 1] if a == "--detect" else int(args[i + 1])
                i += 2
                continue
        elif a == "--json":
            pass
        else:
            text_parts.append(a)
        i += 1
    text = " ".join(text_parts).strip()
    as_json = "--json" in args
    idx = load_index()
    result = {"mode": None, "stack": None, "load": [], "also_consider": [], "always": "SKILL.md"}
    if opts["--detect"]:
        result["stack"] = detect_stack(opts["--detect"])
    if text:
        mode = detect_mode(text)
        result["mode"] = mode
        ranked = score_modules(text, idx)
        mod_by_id = {m["id"]: m for m in idx["modules"]}
        chosen, used = [], 0
        for s, m, hits in ranked:
            if len(chosen) >= opts["--max"]:
                break
            n = line_count(m["file"])
            if used + n > opts["--budget"] and chosen:
                continue
            chosen.append({"id": m["id"], "file": m["file"], "lines": n, "score": round(s, 1), "why": m["use"], "matched": hits[:6]})
            used += n
        # mode defaults fill empty slots
        for mid in idx["modes"].get(mode, []):
            if len(chosen) >= opts["--max"]:
                break
            if mid not in [c["id"] for c in chosen]:
                m = mod_by_id[mid]
                n = line_count(m["file"])
                if used + n <= opts["--budget"] or not chosen:
                    chosen.append({"id": mid, "file": m["file"], "lines": n, "score": 0, "why": m["use"] + " (mode default)", "matched": []})
                    used += n
        # stack adapter if a stack is known and a build/fix is requested
        if result["stack"] and mode in ("build", "fix", "redesign") and "stacks" not in [c["id"] for c in chosen]:
            m = mod_by_id["stacks"]
            chosen.append({"id": "stacks", "file": m["file"], "lines": line_count(m["file"]), "score": 0, "why": "Translate tokens to the detected stack", "matched": []})
        if not chosen:
            for mid in ("behavior", "visual-system"):
                m = mod_by_id[mid]
                chosen.append({"id": mid, "file": m["file"], "lines": line_count(m["file"]), "score": 0, "why": m["use"] + " (fallback)", "matched": []})
        result["load"] = chosen
        rest = [m["id"] for s, m, h in ranked if m["id"] not in [c["id"] for c in chosen]][:3]
        result["also_consider"] = rest
    if as_json:
        print(json.dumps(result, indent=2))
        return 0
    print("Always: SKILL.md (operating procedure)")
    if result["mode"]:
        print(f"Mode: {result['mode']}")
    if result["stack"]:
        print("Stack: " + ", ".join(result["stack"]))
    if result["load"]:
        print("Load in this order:")
        for c in result["load"]:
            m = f" [matched: {', '.join(c['matched'])}]" if c["matched"] else ""
            print(f"  - {c['file']} ({c['lines']} lines): {c['why']}{m}")
        tot = sum(c["lines"] for c in result["load"])
        print(f"Total reference lines: {tot}")
    if result["also_consider"]:
        print("Also consider if needed: " + ", ".join(result["also_consider"]))
    if not text and not result["stack"]:
        print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
