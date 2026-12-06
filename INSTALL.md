# Install

Plain Markdown plus one optional Python script (standard library only, Python 3.8+).

| Tool | How |
|---|---|
| Agents with skill folders | Copy this folder to the agent's skills directory (for example `~/.claude/skills/anogre-ultimate-ui-ux/` or `.claude/skills/anogre-ultimate-ui-ux/`). `SKILL.md` is the entry point. |
| Agents that read `AGENTS.md` | Copy `AGENTS.md` (single self-contained file) to your project root. |
| Gemini CLI / Claude-style memory files | Save `AGENTS.md` as `GEMINI.md` or `CLAUDE.md`. |
| Cursor | Save `AGENTS.md` as `.cursor/rules/anogre-ui-ux.mdc` with frontmatter `alwaysApply: true`. |
| Copilot | Save as `.github/copilot-instructions.md`. |
| Any chat without files | Paste `AGENTS.md` as the system prompt. |

Audit script: `python3 scripts/audit.py path/to/project` (add `--json` or `--strict`).

Part selector: `python3 scripts/route.py "task" --detect .` (prints which references to load).

Rendered UX tests (optional): `pip install playwright && playwright install chromium`, then `python3 scripts/uxtest.py <url-or-file> --out ux-report` or add `--flow flow.json`. Without Playwright the scripts print a clear message and the agent falls back to the static audit.

## npm

Install the package in your project with the standard npm command:

```sh
npm i anogre-ultimate-ui-ux
```

Then use its CLI to install the skill files for your agent:

```sh
npx anogre-ui-ux init
```

The package includes `assets/logo.svg` (wordmark) and `assets/logo-mark.svg` (standalone mark) for reuse.

Other CLI commands:

```
npx anogre-ui-ux init                 # skill folder into .claude/skills
npx anogre-ui-ux init --agent all     # AGENTS.md, Cursor, Copilot too
npx anogre-ui-ux route "build a SaaS billing page" --detect .
npx anogre-ui-ux audit .
npx anogre-ui-ux test index.html --out ux-report
```

Alternatively, run commands with `npm exec anogre-ui-ux -- <command>`. For example:

```sh
npm exec anogre-ui-ux -- route "build a SaaS billing page" --detect .
```

### GitHub Packages (optional)

The repository includes a workflow to publish a scoped package to GitHub Packages when a GitHub Release is published. GitHub Actions must be enabled and the workflow must complete successfully before this install is available:

```sh
npm i @anugrah-jacob/anogre-ultimate-ui-ux --registry=https://npm.pkg.github.com
```

GitHub Packages requires authentication. After the package has been published, create a GitHub personal access token (classic) with `read:packages`, then add the following to your user-level `~/.npmrc`. Never commit this token or put it in a project's `.npmrc`.

```ini
@anugrah-jacob:registry=https://npm.pkg.github.com
//npm.pkg.github.com/:_authToken=YOUR_GITHUB_TOKEN
```

The unscoped npmjs install command above remains the recommended quick start.
