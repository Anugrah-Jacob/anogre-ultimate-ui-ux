#!/usr/bin/env python3
"""Rendered UX test for agents (needs Python Playwright + Chromium).

  python3 uxtest.py <url-or-file> [--out ./ux-report] [--viewports 320,375,768,1280]
  python3 uxtest.py <url-or-file> --flow flows/signup.json [--out DIR]
  python3 uxtest.py <url> --json

Exit code 1 when any error-level finding exists. Findings: error / warn / info.
Install: pip install playwright && playwright install chromium
"""
import json, os, sys, time, pathlib

try:
    from playwright.sync_api import sync_playwright
except Exception:
    sync_playwright = None

JS_PAGE = r"""
() => {
  const out = {overflow:false, small:[], tiny:[], contrast:[], noDims:0, ctas:0, firstText:0, h1:0, scrollW:0, clientW:0};
  const de = document.documentElement;
  out.scrollW = de.scrollWidth; out.clientW = de.clientWidth;
  out.overflow = de.scrollWidth > de.clientWidth + 1;
  const vis = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width>0 && r.height>0 && s.visibility!=='hidden' && s.display!=='none' && +s.opacity>0; };
  const sel = el => { let s = el.tagName.toLowerCase(); if (el.id) s += '#'+el.id;
    else if (el.className && typeof el.className==='string') s += '.'+el.className.trim().split(/\s+/).slice(0,2).join('.'); return s; };
  const cv = document.createElement('canvas'); cv.width = cv.height = 1; const cx = cv.getContext('2d', {willReadFrequently:true});
  const parse = c => { if (!c || c==='transparent') return {r:0,g:0,b:0,a:0}; cx.clearRect(0,0,1,1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0,0,1,1);
    const d = cx.getImageData(0,0,1,1).data; return {r:d[0],g:d[1],b:d[2],a:d[3]/255}; };
  const lum = c => { const f = v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4); }; return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b); };
  const bg = el => { let e = el; while (e) { const c = parse(getComputedStyle(e).backgroundColor); if (c && c.a>0.95) return c; e = e.parentElement; } return {r:255,g:255,b:255,a:1}; };
  const interactive = document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=tab],[role=menuitem],[tabindex]:not([tabindex="-1"])');
  interactive.forEach(el => { if(!vis(el)) return; let r = el.getBoundingClientRect();
    if (el.tagName==='INPUT' && /checkbox|radio/.test(el.type)) { const l = el.closest('label') || (el.id && document.querySelector('label[for="'+el.id+'"]')); if (l) r = l.getBoundingClientRect(); }
    const inlineLink = el.tagName==='A' && getComputedStyle(el).display==='inline';
    if (inlineLink) return;
    if (r.width<24 || r.height<24) out.small.push({el:sel(el), w:Math.round(r.width), h:Math.round(r.height), level:'error'});
    else if (r.width<44 || r.height<44) out.small.push({el:sel(el), w:Math.round(r.width), h:Math.round(r.height), level:'warn'}); });
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set(); let n;
  while ((n = walker.nextNode())) { const t = n.textContent.trim(); if (t.length<2) continue; const el = n.parentElement;
    if (!el || seen.has(el) || !vis(el)) continue; seen.add(el);
    const s = getComputedStyle(el); const fs = parseFloat(s.fontSize);
    if (fs < 12) out.tiny.push({el:sel(el), size:fs});
    const fg = parse(s.color); if (!fg) continue; const b = bg(el);
    const a = fg.a; const mix = {r:fg.r*a+b.r*(1-a), g:fg.g*a+b.g*(1-a), b:fg.b*a+b.b*(1-a)};
    const L1 = lum(mix), L2 = lum(b); const ratio = (Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const large = fs>=24 || (fs>=18.66 && +s.fontWeight>=700); const need = large?3:4.5;
    if (ratio < need) out.contrast.push({el:sel(el), ratio:+ratio.toFixed(2), need, text:t.slice(0,30)}); }
  document.querySelectorAll('img').forEach(i => { if (vis(i) && !(i.getAttribute('width') && i.getAttribute('height')) && !getComputedStyle(i).aspectRatio.match(/\d/)) out.noDims++; });
  out.h1 = document.querySelectorAll('h1').length;
  const vh = innerHeight; let txt = 0;
  document.querySelectorAll('body *').forEach(e => { if(!vis(e)) return; const r = e.getBoundingClientRect(); if (r.top<vh && r.bottom>0 && e.children.length===0) txt += (e.textContent||'').trim().split(/\s+/).filter(Boolean).length; });
  out.firstText = txt;
  document.querySelectorAll('a[href],button,[role=button]').forEach(e => { if(!vis(e)) return; const r = e.getBoundingClientRect(); if (r.top<vh && r.bottom>0) { const s = getComputedStyle(e); const bgc = parse(s.backgroundColor); if (bgc && bgc.a>0.5) out.ctas++; } });
  return out;
}
"""

JS_FOCUS = r"""
() => { const e = document.activeElement; if (!e || e===document.body) return null;
  const s = getComputedStyle(e); const r = e.getBoundingClientRect();
  const name = e.tagName.toLowerCase() + (e.id?'#'+e.id:'') + ' "' + ((e.innerText||e.getAttribute('aria-label')||e.value||'').trim().slice(0,24)) + '"';
  const ring = (s.outlineStyle!=='none' && parseFloat(s.outlineWidth)>0) || (s.boxShadow && s.boxShadow!=='none');
  return {name, ring, inView: r.bottom>0 && r.top<innerHeight, key: e.tagName+(e.id||'')+Math.round(r.top)+'-'+Math.round(r.left)}; }
"""

CHECKLIST = """Manual rendered checklist (use your agent's own browser):
1. Open the page. Resize to 320, 375, 768, 1280 wide. Screenshot each. Any horizontal scroll? Clipped or overlapping content?
2. Console: any errors or failed requests? Reload on a throttled network if possible.
3. Keyboard: press Tab through the page. Is the order logical? Is focus always visible? Any trap? Can you open/close dialogs and menus with Esc/Enter/Space?
4. Text 200%: set root font-size to 200%. Anything overflow or clip?
5. Reduced motion and dark scheme: emulate both. Infinite animations stopped? Contrast fine?
6. First view: is there one obvious primary action? Can a stranger say what this is in 5 seconds?
7. Tap targets (>= 44px recommended, 24px minimum) and text size (>= 16px body).
8. Loading, empty and error states: trigger each. Are they designed, honest and recoverable?
9. Run the in-page script (uxtest.py --print-js) and read the numbers.
10. Run flows: core task, error path, recovery path. Count steps and dead ends."""


def target(arg):
    if arg.startswith(("http://", "https://", "file://")): return arg
    return pathlib.Path(arg).resolve().as_uri()

def add(findings, level, vp, rule, msg):
    findings.append({"level": level, "viewport": vp, "rule": rule, "msg": msg})

def run_viewport(browser, url, w, outdir, findings):
    h = 800 if w >= 768 else 700
    ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, has_touch=w < 768)
    page = ctx.new_page()
    errs, failed = [], []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.on("requestfailed", lambda r: failed.append(r.url[:80]))
    page.add_init_script("""window.__cls=0;window.__lcp=0;
      new PerformanceObserver(l=>{for(const e of l.getEntries()) if(!e.hadRecentInput) window.__cls+=e.value}).observe({type:'layout-shift',buffered:true});
      new PerformanceObserver(l=>{const a=l.getEntries();window.__lcp=a[a.length-1].startTime}).observe({type:'largest-contentful-paint',buffered:true});""")
    t0 = time.time()
    page.goto(url, wait_until="load", timeout=30000)
    page.wait_for_timeout(600)
    vp = f"{w}px"
    page.screenshot(path=str(outdir / f"{w}-top.png"))
    page.screenshot(path=str(outdir / f"{w}-full.png"), full_page=True)
    r = page.evaluate(JS_PAGE)
    if r["overflow"]: add(findings, "error", vp, "overflow-x", f"Horizontal overflow: content {r['scrollW']}px in {r['clientW']}px viewport")
    for s in r["small"][:8]:
        add(findings, s["level"], vp, "tap-target", f"{s['el']} is {s['w']}x{s['h']}px (min 24 error, 44 recommended)")
    if len(r["small"]) > 8: add(findings, "info", vp, "tap-target", f"...and {len(r['small'])-8} more small targets")
    for s in r["tiny"][:5]: add(findings, "warn", vp, "small-text", f"{s['el']} text is {s['size']}px")
    for c in r["contrast"][:8]: add(findings, "error" if c["ratio"] < 3 else "warn", vp, "contrast", f"{c['el']} \"{c['text']}\" ratio {c['ratio']} (needs {c['need']})")
    if len(r["contrast"]) > 8: add(findings, "info", vp, "contrast", f"...and {len(r['contrast'])-8} more contrast issues")
    if r["noDims"]: add(findings, "warn", vp, "image-dims", f"{r['noDims']} images lack width/height or aspect-ratio (layout shift)")
    if r["h1"] != 1: add(findings, "warn", vp, "h1", f"{r['h1']} h1 elements (expected 1)")
    if r["ctas"] == 0: add(findings, "warn", vp, "first-view-cta", "No filled call to action visible in the first viewport")
    if r["ctas"] > 3: add(findings, "warn", vp, "first-view-noise", f"{r['ctas']} filled buttons in first viewport (too many loud things)")
    if r["firstText"] > 120: add(findings, "info", vp, "first-view-text", f"{r['firstText']} words in first viewport (consider less)")
    if errs: add(findings, "error", vp, "console", f"{len(errs)} console error(s): {errs[0][:100]}")
    if failed: add(findings, "warn", vp, "failed-request", f"{len(failed)} failed request(s): {failed[0]}")
    m = page.evaluate("()=>({cls:window.__cls||0,lcp:window.__lcp||0})")
    if m["cls"] > 0.1: add(findings, "warn", vp, "cls", f"CLS {m['cls']:.3f} (target < 0.1)")
    if m["lcp"] > 2500: add(findings, "warn", vp, "lcp", f"LCP {m['lcp']:.0f}ms (target < 2500ms; local/throttle may differ)")
    # keyboard walkthrough
    seen, noring, steps = set(), [], 0
    page.evaluate("()=>{document.activeElement&&document.activeElement.blur();window.scrollTo(0,0)}")
    for _ in range(60):
        page.keyboard.press("Tab"); steps += 1
        f = page.evaluate(JS_FOCUS)
        if not f: continue
        if f["key"] in seen: break
        seen.add(f["key"])
        if not f["ring"]: noring.append(f["name"])
    if steps and not seen: add(findings, "error", vp, "keyboard", "Tab never reached any element")
    if noring: add(findings, "warn", vp, "focus-visible", f"{len(noring)} focus stops with no visible outline/shadow, e.g. {noring[0]}")
    add(findings, "info", vp, "keyboard", f"{len(seen)} focus stops reached by Tab")
    # 200% text
    page.add_style_tag(content="html{font-size:200% !important}")
    page.wait_for_timeout(200)
    r2 = page.evaluate("()=>document.documentElement.scrollWidth>document.documentElement.clientWidth+1")
    if r2: add(findings, "warn", vp, "text-200", "Horizontal overflow when root font-size is 200%")
    page.screenshot(path=str(outdir / f"{w}-text200.png"))
    ctx.close()
    # reduced motion & dark
    ctx = browser.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce")
    p2 = ctx.new_page(); p2.goto(url, wait_until="load"); p2.wait_for_timeout(300)
    running = p2.evaluate("()=>document.getAnimations().filter(a=>a.playState==='running'&&(a.effect&&a.effect.getTiming().iterations===Infinity)).length")
    if running: add(findings, "warn", vp, "reduced-motion", f"{running} infinite animation(s) still running with prefers-reduced-motion")
    ctx.close()
    if w in (375, 1280) or True:
        ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme="dark")
        p3 = ctx.new_page(); p3.goto(url, wait_until="load"); p3.wait_for_timeout(300)
        p3.screenshot(path=str(outdir / f"{w}-dark.png"))
        rd = p3.evaluate(JS_PAGE)
        if rd["contrast"]: add(findings, "warn", vp + " dark", "contrast", f"{len(rd['contrast'])} contrast issue(s) in dark scheme, e.g. {rd['contrast'][0]['el']} {rd['contrast'][0]['ratio']}")
        ctx.close()

def run_flow(browser, base, flowfile, outdir):
    flow = json.load(open(flowfile, encoding="utf-8"))
    vw, vh = flow.get("viewport", [1280, 800])
    ctx = browser.new_context(viewport={"width": vw, "height": vh})
    page = ctx.new_page(); errs = []
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    report = {"name": flow.get("name", "flow"), "steps": [], "clicks": 0, "keys": 0, "dead_ends": [], "console_errors": errs}
    t_all = time.time(); ok = True
    for i, st in enumerate(flow["steps"], 1):
        t0 = time.time(); do = st["do"]; res = {"n": i, "do": do, "ok": True, "note": ""}
        try:
            before = page.url + str(len(page.content()))
            if do == "goto":
                u = st["url"]; u = u if u.startswith(("http", "file")) else base.rstrip("/") + "/" + u.lstrip("/")
                page.goto(u, wait_until="load", timeout=20000)
            elif do == "click":
                loc = page.get_by_role(st["role"], name=st["text"]) if st.get("role") else page.get_by_text(st["text"], exact=False)
                loc.first.click(timeout=5000); report["clicks"] += 1
            elif do == "fill":
                loc = page.get_by_label(st["label"]) if st.get("label") else page.get_by_placeholder(st["placeholder"])
                loc.first.fill(st["value"], timeout=5000); report["keys"] += len(st["value"])
            elif do == "expect":
                page.get_by_text(st["text"], exact=False).first.wait_for(timeout=st.get("timeout", 5000))
            elif do == "press":
                page.keyboard.press(st["key"]); report["keys"] += 1
            elif do == "wait":
                page.wait_for_timeout(st.get("ms", 500))
            page.wait_for_timeout(250)
            if do in ("click",) and before == page.url + str(len(page.content())):
                res["note"] = "no visible change after action (no feedback)"; report["dead_ends"].append(f"step {i}: {res['note']}")
        except Exception as e:
            res["ok"] = False; res["note"] = str(e).splitlines()[0][:140]; ok = False
            report["dead_ends"].append(f"step {i} failed: {res['note']}")
            page.screenshot(path=str(outdir / f"flow-step{i}-fail.png"))
        res["seconds"] = round(time.time() - t0, 2); report["steps"].append(res)
        if not res["ok"]: break
    page.screenshot(path=str(outdir / "flow-final.png"))
    secs = round(time.time() - t_all, 1); b = flow.get("budget", {})
    report["seconds"] = secs; report["completed"] = ok
    over = []
    if b.get("max_steps") and len(flow["steps"]) > b["max_steps"]: over.append("steps")
    if b.get("max_seconds") and secs > b["max_seconds"]: over.append("seconds")
    report["budget_met"] = not over; report["budget_over"] = over
    ctx.close(); return report

def main():
    a = sys.argv[1:]
    if "--print-js" in a:
        print("// Evaluate in any browser (agent browser tool, DevTools console). Returns JSON findings.\n(" + JS_PAGE.strip() + ")()"); return 0
    if "--checklist" in a:
        print(CHECKLIST); return 0
    if sync_playwright is None:
        print("Playwright for Python is not installed. Run: pip install playwright && playwright install chromium\n"
              "Alternatives: use your agent's own browser tool with `--print-js` and `--checklist`, or run scripts/audit.py and review each breakpoint by hand.")
        return 2
    if not a or a[0].startswith("--"):
        print(__doc__); return 0
    url = target(a[0])
    def opt(n, d=None): return a[a.index(n)+1] if n in a and a.index(n)+1 < len(a) else d
    out = pathlib.Path(opt("--out", "./ux-report")); out.mkdir(parents=True, exist_ok=True)
    vps = [int(x) for x in opt("--viewports", "320,375,768,1280").split(",")]
    findings = []
    with sync_playwright() as p:
        try: browser = p.chromium.launch()
        except Exception as e:
            print("Chromium is not available:", str(e).splitlines()[0], "\nRun: playwright install chromium"); return 2
        if "--flow" in a:
            rep = run_flow(browser, url, opt("--flow"), out)
            browser.close()
            if "--json" in a: print(json.dumps(rep, indent=2))
            else:
                print(f"Flow: {rep['name']}  completed={rep['completed']}  {rep['seconds']}s  clicks={rep['clicks']} keys={rep['keys']}  budget_met={rep['budget_met']}")
                for s in rep["steps"]: print(f"  {s['n']:2} {'ok ' if s['ok'] else 'FAIL'} {s['do']:7} {s['seconds']}s {s['note']}")
                for d in rep["dead_ends"]: print("  dead end:", d)
                if rep["console_errors"]: print("  console errors:", rep["console_errors"][:3])
            return 0 if rep["completed"] and not rep["console_errors"] else 1
        for w in vps:
            try: run_viewport(browser, url, w, out, findings)
            except Exception as e: add(findings, "error", f"{w}px", "run", str(e).splitlines()[0][:140])
        browser.close()
    if "--json" in a: print(json.dumps(findings, indent=2))
    else:
        order = {"error": 0, "warn": 1, "info": 2}
        for f in sorted(findings, key=lambda x: order[x["level"]]):
            print(f"[{f['level'].upper():5}] {f['viewport']:>10} {f['rule']:15} {f['msg']}")
        c = {k: sum(1 for f in findings if f["level"] == k) for k in order}
        print(f"\n{c['error']} errors, {c['warn']} warnings, {c['info']} notes. Screenshots: {out}/")
    (out / "findings.json").write_text(json.dumps(findings, indent=2))
    return 1 if any(f["level"] == "error" for f in findings) else 0

if __name__ == "__main__":
    sys.exit(main())
