#!/usr/bin/env python3
"""Static UI audit for HTML/CSS. Standard library only.

Usage:
  python3 audit.py <file-or-folder> [--json] [--strict]

Checks accessibility, semantics, responsiveness and common UI-quality mistakes in
.html/.htm/.css/.vue/.svelte/.jsx/.tsx files (markup is parsed best-effort).
Exit code: 1 if any error (or any warning with --strict), else 0.
It is a fast first pass, not a replacement for keyboard testing or visual review.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

MARKUP_EXT = {".html", ".htm", ".vue", ".svelte", ".jsx", ".tsx", ".astro"}
CSS_EXT = {".css"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".venv", "vendor"}


class Issue:
    def __init__(self, level, rule, msg, file, line):
        self.level, self.rule, self.msg, self.file, self.line = level, rule, msg, file, line

    def as_dict(self):
        return self.__dict__

    def __str__(self):
        return f"{self.file}:{self.line}: {self.level.upper():5} [{self.rule}] {self.msg}"


class Page(HTMLParser):
    VOID = {"img", "input", "br", "hr", "meta", "link", "source", "area", "base", "col", "embed", "wbr"}

    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.issues = []
        self.stack = []
        self.has = {"doctype": False, "lang": False, "viewport": False, "title": False, "main": False}
        self.h1 = 0
        self.last_heading = 0
        self.labels_for = set()
        self.wrapped_label_depth = 0
        self.controls = []  # (line, attrs, wrapped)
        self.ids = set()
        self.text_buf = []
        self.in_style = False
        self.style_chunks = []
        self.title_text = ""
        self.in_title = False
        self.current_interactive = None  # [tag, attrs, line, text]
        self.is_full_doc = False

    def add(self, level, rule, msg):
        self.issues.append(Issue(level, rule, msg, self.path, self.getpos()[0]))

    def handle_decl(self, decl):
        if decl.lower().startswith("doctype"):
            self.has["doctype"] = True

    def handle_starttag(self, tag, attrs):
        a = {k: (v if v is not None else "") for k, v in attrs}
        if tag == "html":
            self.is_full_doc = True
            if a.get("lang"):
                self.has["lang"] = True
        if tag == "meta" and a.get("name", "").lower() == "viewport":
            self.has["viewport"] = True
            c = a.get("content", "").replace(" ", "").lower()
            if "user-scalable=no" in c or "maximum-scale=1" in c or "maximum-scale=1.0" in c:
                self.add("error", "zoom-disabled", "Viewport disables pinch zoom (user-scalable=no / maximum-scale=1).")
        if tag == "title":
            self.in_title = True
        if tag == "main" or a.get("role") == "main":
            self.has["main"] = True
        if tag == "style":
            self.in_style = True
        if "id" in a:
            self.ids.add(a["id"])
        if "style" in a:
            self.style_chunks.append((self.getpos()[0], "*{" + a["style"] + "}"))

        if re.fullmatch(r"h[1-6]", tag):
            lvl = int(tag[1])
            if lvl == 1:
                self.h1 += 1
            if self.last_heading and lvl > self.last_heading + 1:
                self.add("warn", "heading-skip", f"Heading jumps from h{self.last_heading} to h{lvl}.")
            self.last_heading = lvl

        if tag == "img":
            if "alt" not in a:
                self.add("error", "img-alt", "<img> has no alt attribute (use alt=\"\" if decorative).")
            if not (a.get("width") and a.get("height")) and "aspect-ratio" not in a.get("style", ""):
                self.add("warn", "img-size", "<img> lacks width/height (causes layout shift).")
            if a.get("loading") == "lazy" and a.get("fetchpriority") == "high":
                self.add("warn", "lcp-lazy", "Image is both lazy and high priority; hero images should not be lazy.")
        if tag == "svg" and "aria-hidden" not in a and "role" not in a and "aria-label" not in a and "aria-labelledby" not in a:
            self.add("info", "svg-name", "Inline <svg> has no role/aria-label/aria-hidden; mark decorative SVGs aria-hidden=\"true\".")

        if tag == "label":
            if a.get("for"):
                self.labels_for.add(a["for"])
            self.wrapped_label_depth += 1
        if tag in {"input", "select", "textarea"}:
            t = a.get("type", "text").lower()
            if t not in {"hidden", "submit", "button", "reset", "image"}:
                self.controls.append((self.getpos()[0], a, self.wrapped_label_depth > 0, tag))
            if t == "number" and re.search(r"(card|zip|postal|otp|code|pin|phone|tel)", (a.get("name", "") + a.get("id", "") + a.get("autocomplete", "")).lower()):
                self.add("warn", "input-number", "type=\"number\" used for an identifier-like field; use inputmode=\"numeric\" with type=\"text\".")
        if tag == "form" and a.get("method", "get").lower() == "get" and re.search(r"password", a.get("action", "")):
            self.add("error", "form-get", "Sensitive form uses GET.")

        if "tabindex" in a:
            try:
                if int(a["tabindex"]) > 0:
                    self.add("error", "tabindex-positive", "Positive tabindex breaks natural focus order.")
            except ValueError:
                pass
        if tag in {"div", "span"} and ("onclick" in a or "@click" in a or "(click)" in a) and "role" not in a:
            self.add("error", "fake-button", f"<{tag}> with click handler and no role; use <button> or <a href>.")
        if tag in {"div", "span"} and a.get("role") in {"button", "link"} and "tabindex" not in a:
            self.add("error", "role-focus", f"<{tag} role=\"{a.get('role')}\"> is not keyboard focusable (add tabindex=\"0\" + key handlers, or use native element).")
        if tag == "a" and "href" not in a and "role" not in a and "onclick" in a:
            self.add("warn", "anchor-no-href", "<a> used as a button without href.")
        if tag == "a" and a.get("target") == "_blank" and "noopener" not in a.get("rel", "") and "noreferrer" not in a.get("rel", ""):
            self.add("warn", "blank-rel", "target=\"_blank\" without rel=\"noopener\".")
        if tag in {"video", "audio"} and "autoplay" in a and "muted" not in a:
            self.add("warn", "autoplay", "Autoplay media without muted; avoid surprise sound.")
        if tag == "marquee" or tag == "blink":
            self.add("error", "obsolete", f"<{tag}> is obsolete and inaccessible.")
        if tag == "button" and "type" not in a:
            self.add("info", "button-type", "<button> without type (defaults to submit inside forms).")
        if a.get("role") == "presentation" or a.get("aria-hidden") == "true":
            if tag in {"a", "button", "input", "select", "textarea"} and a.get("tabindex") != "-1":
                self.add("error", "hidden-focusable", f"<{tag}> is hidden from assistive tech but still focusable.")
        if tag == "table" and self.stack and False:
            pass

        if tag in {"a", "button"} or a.get("role") in {"button", "link"}:
            self.current_interactive = [tag, a, self.getpos()[0], ""]
        if tag == "img" and self.current_interactive is not None:
            self.current_interactive[3] += " " + a.get("alt", "")
            if a.get("alt"):
                self.current_interactive[1].setdefault("_img_alt", a.get("alt"))
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
            self.has["title"] = bool(self.title_text.strip())
        if tag == "style":
            self.in_style = False
        if tag == "label":
            self.wrapped_label_depth = max(0, self.wrapped_label_depth - 1)
        if tag in {"a", "button"} and self.current_interactive and self.current_interactive[0] == tag:
            t, a, line, txt = self.current_interactive
            named = txt.strip() or a.get("aria-label") or a.get("aria-labelledby") or a.get("title") or a.get("_img_alt")
            if not named:
                self.issues.append(Issue("error", "no-name", f"<{t}> has no accessible name (text, aria-label or labelled image).", self.path, line))
            if t == "a" and txt.strip().lower() in {"click here", "here", "read more", "more", "link"}:
                self.issues.append(Issue("warn", "link-text", f"Vague link text \"{txt.strip()}\".", self.path, line))
            self.current_interactive = None
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self.in_title:
            self.title_text += data
        if self.in_style:
            self.style_chunks.append((self.getpos()[0], data))
        if self.current_interactive is not None:
            self.current_interactive[3] += data

    def finish(self, text):
        if self.is_full_doc or self.has["doctype"]:
            if not self.has["doctype"]:
                self.issues.append(Issue("warn", "doctype", "Missing <!DOCTYPE html>.", self.path, 1))
            if not self.has["lang"]:
                self.issues.append(Issue("error", "html-lang", "<html> has no lang attribute.", self.path, 1))
            if not self.has["viewport"]:
                self.issues.append(Issue("error", "viewport", "Missing <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.", self.path, 1))
            if not self.has["title"]:
                self.issues.append(Issue("error", "title", "Missing or empty <title>.", self.path, 1))
            if not self.has["main"]:
                self.issues.append(Issue("warn", "main", "No <main> landmark.", self.path, 1))
            if self.h1 == 0:
                self.issues.append(Issue("warn", "h1", "No <h1> on the page.", self.path, 1))
            if self.h1 > 1:
                self.issues.append(Issue("warn", "h1", f"{self.h1} <h1> elements; use one main heading per page.", self.path, 1))
            if "color-scheme" not in text:
                self.issues.append(Issue("info", "color-scheme", "No color-scheme declared (meta or CSS); native controls and scrollbars will not follow dark mode.", self.path, 1))
        for line, a, wrapped, tag in self.controls:
            labelled = (a.get("id") and a["id"] in self.labels_for) or wrapped or a.get("aria-label") or a.get("aria-labelledby")
            if not labelled:
                if a.get("placeholder"):
                    self.issues.append(Issue("error", "placeholder-label", "Field relies on placeholder as its only label.", self.path, line))
                else:
                    self.issues.append(Issue("error", "input-label", f"<{tag}> has no label.", self.path, line))
            elif a.get("id") and a["id"] not in self.labels_for and not wrapped and not a.get("aria-label") and not a.get("aria-labelledby"):
                pass
            if a.get("type", "").lower() in {"email", "tel", "password"} and "autocomplete" not in a:
                self.issues.append(Issue("info", "autocomplete", f"type={a.get('type')} field without autocomplete attribute.", self.path, line))
        css = "\n".join(c for _, c in self.style_chunks)
        if css.strip():
            self.issues.extend(audit_css(css, self.path, line_offset=self.style_chunks[0][0] - 1))


def audit_css(css, path, line_offset=0):
    out = []
    clean = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), css, flags=re.S)

    def ln(i):
        return clean.count("\n", 0, i) + 1 + line_offset

    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", clean):
        sel, body = m.group(1).strip(), m.group(2)
        pos = m.start()
        if re.search(r"outline\s*:\s*(none|0)\b", body) and ":focus-visible" not in sel:
            has_replacement = re.search(r"(box-shadow|border|outline)\s*:", body.replace("outline: none", "").replace("outline:none", ""))
            if not has_replacement or ":focus" in sel and ":focus-visible" not in sel:
                out.append(Issue("error", "focus-outline", f"`{sel[:40]}` removes outline without a visible replacement.", path, ln(pos)))
        for fm in re.finditer(r"font-size\s*:\s*([\d.]+)px", body):
            px = float(fm.group(1))
            out.append(Issue("warn" if px >= 12 else "error", "font-px", f"font-size in px ({fm.group(1)}px) ignores user font settings; use rem{' (and below 12px is too small)' if px < 12 else ''}.", path, ln(pos)))
        if re.search(r"(^|[\s,.>+~])(button|\.btn|\.button|input|select|\[role=.?button.?\])\b", sel) and re.search(r"(?<![-\w])height\s*:\s*\d+px", body):
            out.append(Issue("warn", "fixed-height", f"`{sel[:40]}` uses a fixed pixel height on a text control; use min-height/padding so text can grow.", path, ln(pos)))
        if re.search(r"transition\s*:\s*all\b", body):
            out.append(Issue("warn", "transition-all", "`transition: all` animates unintended properties; list specific properties.", path, ln(pos)))
        if re.search(r"(?<![-\w])(height|min-height)\s*:\s*\d+vh\b", body) and "dvh" not in body and "svh" not in body:
            out.append(Issue("info", "vh", "100vh breaks under mobile browser bars; prefer dvh/svh with vh fallback.", path, ln(pos)))
        if re.search(r"(?<![-\w])(width|min-width)\s*:\s*\d{4,}px", body):
            out.append(Issue("warn", "fixed-width", "Large fixed pixel width likely causes horizontal scroll on small screens.", path, ln(pos)))
        if re.search(r"user-select\s*:\s*none", body) and re.search(r"(body|html|p\b|article|main)", sel):
            out.append(Issue("warn", "user-select", "user-select:none on content blocks prevents copying.", path, ln(pos)))
        if re.search(r"touch-action\s*:\s*none", body) and not re.search(r"canvas|draw|map", sel, re.I):
            out.append(Issue("warn", "touch-action", "touch-action:none blocks scrolling; use pan-x/pan-y.", path, ln(pos)))
        if re.search(r"letter-spacing\s*:\s*-?[\d.]+px", body) is None and False:
            pass
    if re.search(r"@keyframes|animation\s*:|transition\s*:", clean) and "prefers-reduced-motion" not in clean:
        out.append(Issue("warn", "reduced-motion", "Animations/transitions present but no prefers-reduced-motion handling.", path, 1 + line_offset))
    if re.search(r":hover", clean) and ":focus-visible" not in clean and ":focus" not in clean:
        out.append(Issue("warn", "hover-only", "Hover styles exist but no :focus-visible styles.", path, 1 + line_offset))
    n = len(re.findall(r"!important", clean))
    if n > 8:
        out.append(Issue("info", "important", f"{n} uses of !important; consider cascade layers/specificity cleanup.", path, 1 + line_offset))
    sizes = set(re.findall(r"font-size\s*:\s*([^;}]+)", clean))
    if len(sizes) > 10:
        out.append(Issue("info", "type-scale", f"{len(sizes)} distinct font-size values; define a type scale of about 6-8 steps.", path, 1 + line_offset))
    return out


SLOP_HEX = r"#(?:6366f1|8b5cf6|7c3aed|a855f7|4f46e5|6d28d9|9333ea)\b"
EMOJI_ICON = re.compile("[\U0001F680\U0001F4A1\U0001F3AF\U0001F4CA\U0001F512\u26A1\U0001F525\U0001F31F\u2728\U0001F4C8\U0001F6E1\U0001F9E0\U0001F4AC\U0001F4B0\U0001F916\U0001F3A8]")


def audit_slop(text, path):
    """Generic-AI-look tells. Warnings only: judge in context."""
    out = []
    def ln(m):
        return text.count("\n", 0, m.start()) + 1
    for m in re.finditer(r"(-webkit-)?background-clip\s*:\s*text|bg-clip-text|text-transparent", text):
        out.append(Issue("warn", "gradient-text", "Gradient text is a common generic-AI tell; use solid ink and let size/weight carry emphasis.", path, ln(m)))
        break
    m = re.search(SLOP_HEX, text, re.I)
    if m:
        out.append(Issue("warn", "default-indigo", "Default indigo/violet palette value found; derive brand color from purpose and audience instead.", path, ln(m)))
    m = re.search(r"\b(indigo|violet|purple)-(400|500|600|700)\b", text)
    if m:
        out.append(Issue("warn", "default-indigo", "Tailwind default indigo/violet/purple class found; define your own palette in the theme.", path, ln(m)))
    m = re.search(r"<pre\b", text, re.I)
    if m and not re.search(r"copy|clipboard|enhance\.js", text, re.I):
        out.append(Issue("info", "code-copy", "Code/command block without a copy button; add assets/enhance.js or a copy control.", path, ln(m)))
    m = re.search(r"font-family\s*:[^;{}]*(comic sans|papyrus|brush script)", text, re.I)
    if m:
        out.append(Issue("warn", "font-choice", "Novelty font used; prefer a clean, readable family.", path, ln(m)))
    m = re.search(r"lorem ipsum|dolor sit amet", text, re.I)
    if m:
        out.append(Issue("error", "lorem", "Placeholder lorem ipsum text; write real copy.", path, ln(m)))
    m = EMOJI_ICON.search(text)
    if m:
        out.append(Issue("warn", "emoji-icon", "Emoji used as an icon/feature marker; use a consistent icon set or none.", path, ln(m)))
    return out


def audit_file(path):
    ext = os.path.splitext(path)[1].lower()
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError as e:
        return [Issue("error", "read", str(e), path, 1)]
    if ext in CSS_EXT:
        return audit_css(text, path) + audit_slop(text, path)
    if ext in MARKUP_EXT:
        p = Page(path)
        try:
            p.feed(text)
            p.close()
        except Exception as e:  # malformed markup should not crash the audit
            p.issues.append(Issue("info", "parse", f"Parser stopped early: {e}", path, 1))
        p.finish(text)
        return p.issues + audit_slop(text, path)
    return []


def collect(target):
    if os.path.isfile(target):
        return [target]
    files = []
    for root, dirs, names in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            if os.path.splitext(n)[1].lower() in MARKUP_EXT | CSS_EXT:
                files.append(os.path.join(root, n))
    return sorted(files)


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    files = []
    for t in args:
        files.extend(collect(t))
    issues = []
    for f in files:
        issues.extend(audit_file(f))
    order = {"error": 0, "warn": 1, "info": 2}
    issues.sort(key=lambda i: (order[i.level], i.file, i.line))
    counts = {k: sum(1 for i in issues if i.level == k) for k in order}
    if "--json" in argv:
        print(json.dumps({"files": len(files), "counts": counts, "issues": [i.as_dict() for i in issues]}, indent=2))
    else:
        for i in issues:
            print(i)
        print(f"\n{len(files)} file(s): {counts['error']} error(s), {counts['warn']} warning(s), {counts['info']} note(s)")
    if counts["error"] or ("--strict" in argv and counts["warn"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
