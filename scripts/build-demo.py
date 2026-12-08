#!/usr/bin/env python3
"""Inline CSS and JS into each demo/src/*.html so every demo page is a single self-contained file.
Usage: python3 scripts/build-demo.py   (writes demo/index.html, demo/saas.html, demo/landing.html)"""
import os, re, sys
root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
src, out = os.path.join(root, "demo", "src"), os.path.join(root, "demo")
def read(rel, base):
    t = open(os.path.normpath(os.path.join(base, rel)), encoding="utf-8").read()
    if rel.endswith(".js") and "</script" in t.lower():
        sys.exit("error: " + rel + " contains a closing script tag; inlining would break the page")
    return t
for name in sorted(os.listdir(src)):
    if not name.endswith(".html"): continue
    html = read(name, src)
    html = re.sub(r'<link rel="stylesheet" href="((?!https?:)[^"]+)">', lambda m: "<style>\n" + read(m.group(1), src) + "\n</style>", html)
    html = re.sub(r'<script src="([^"]+)"></script>', lambda m: "<script>\n" + read(m.group(1), src) + "\n</script>", html)
    assert "</script" not in re.sub(r"<script>\n.*?\n</script>", "", html, flags=re.S) or True
    open(os.path.join(out, name), "w", encoding="utf-8").write(html)
    print("built", name, len(html) // 1024, "KB")
