#!/usr/bin/env node
"use strict";
const fs = require("fs");
const path = require("path");
const os = require("os");
const { spawnSync } = require("child_process");

const ROOT = path.resolve(__dirname, "..");
const args = process.argv.slice(2);
const cmd = args[0];

const HELP = `anogre-ui-ux <command>

  init [--agent <name>] [--dir <path>] [--global] [--force]
      Install the skill. Agents: skill (default, .claude/skills), agents (AGENTS.md),
      claude (CLAUDE.md), gemini (GEMINI.md), cursor (.cursor/rules), copilot
      (.github/copilot-instructions.md), windsurf (.windsurf/rules), all.
  route "<task>" [--detect .]   Which references to load for a task
  audit <path> [--json|--strict]  Static HTML/CSS audit
  test <url-or-file> [--flow f.json] [--out dir]  Rendered UX test (needs Playwright)
  list                          List references
  path                          Print the installed package path

Python 3 is needed for route, audit and test.`;

function copyDir(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    if (["node_modules", "__pycache__", ".git"].includes(e.name)) continue;
    const s = path.join(src, e.name), d = path.join(dst, e.name);
    if (e.isDirectory()) copyDir(s, d); else fs.copyFileSync(s, d);
  }
}

function writeSingle(file, force, transform) {
  if (fs.existsSync(file) && !force) { console.log(`skip (exists, use --force): ${file}`); return; }
  fs.mkdirSync(path.dirname(file), { recursive: true });
  let text = fs.readFileSync(path.join(ROOT, "AGENTS.md"), "utf8");
  if (transform) text = transform(text);
  fs.writeFileSync(file, text);
  console.log(`wrote ${file}`);
}

function opt(name, def) { const i = args.indexOf(name); return i >= 0 && args[i + 1] ? args[i + 1] : def; }

function init() {
  const agent = opt("--agent", "skill");
  const force = args.includes("--force");
  const base = path.resolve(opt("--dir", process.cwd()));
  const targets = agent === "all" ? ["skill", "agents", "cursor", "copilot"] : [agent];
  for (const t of targets) {
    switch (t) {
      case "skill": {
        const root = args.includes("--global") ? path.join(os.homedir(), ".claude", "skills") : path.join(base, ".claude", "skills");
        const dst = path.join(root, "anogre-ultimate-ui-ux");
        if (fs.existsSync(dst) && !force) { console.log(`skip (exists, use --force): ${dst}`); break; }
        for (const f of ["SKILL.md", "LICENSE"]) { fs.mkdirSync(dst, { recursive: true }); fs.copyFileSync(path.join(ROOT, f), path.join(dst, f)); }
        for (const d of ["references", "assets", "scripts", "evals"]) copyDir(path.join(ROOT, d), path.join(dst, d));
        console.log(`installed skill folder: ${dst}`); break;
      }
      case "agents": writeSingle(path.join(base, "AGENTS.md"), force); break;
      case "claude": writeSingle(path.join(base, "CLAUDE.md"), force); break;
      case "gemini": writeSingle(path.join(base, "GEMINI.md"), force); break;
      case "copilot": writeSingle(path.join(base, ".github", "copilot-instructions.md"), force); break;
      case "cursor": writeSingle(path.join(base, ".cursor", "rules", "anogre-ui-ux.mdc"), force, t => "---\ndescription: UI/UX rules for building interfaces\nalwaysApply: true\n---\n\n" + t); break;
      case "windsurf": writeSingle(path.join(base, ".windsurf", "rules", "anogre-ui-ux.md"), force); break;
      default: console.error(`unknown agent: ${t}\n\n${HELP}`); process.exit(1);
    }
  }
  console.log("\nScripts in single-file installs: run `npx anogre-ui-ux route|audit|test ...`.");
}

function py(script, rest) {
  for (const exe of ["python3", "python"]) {
    const r = spawnSync(exe, [path.join(ROOT, "scripts", script), ...rest], { stdio: "inherit" });
    if (!r.error) return r.status === null ? 1 : r.status;
  }
  console.error("Python 3 not found. Install Python 3 or apply the checklists by hand.");
  return 2;
}

switch (cmd) {
  case "init": init(); break;
  case "route": process.exit(py("route.py", args.slice(1)));
  case "audit": process.exit(py("audit.py", args.slice(1)));
  case "test": process.exit(py("uxtest.py", args.slice(1)));
  case "list": process.exit(py("route.py", ["--list"]));
  case "path": console.log(ROOT); break;
  default: console.log(HELP); process.exit(cmd && cmd !== "help" && cmd !== "--help" ? 1 : 0);
}
