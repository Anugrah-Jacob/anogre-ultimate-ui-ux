# Website copy: Anogre Ultimate UI/UX

Use this for the product page (anogre.com/products/ultimate-ui-ux). A working showcase is in `demo/index.html`, with a SaaS dashboard (`demo/saas.html`) and a landing page (`demo/landing.html`) as extra demos.

---

## Hero

**Open-source UI/UX skill for AI agents**

# Build interfaces people can use, not just screens that look finished.

AI-generated interfaces can look polished while missing what users need: expectations, accessible interactions, and the states that make a product reliable. Anogre gives your AI agent a practical process to understand the task, make clear design decisions, build with your existing stack, and check its work.

```
npm i anogre-ultimate-ui-ux
npx anogre-ui-ux init
```

[See it work] [npm package] [GitHub]

Free and MIT licensed. Works with any agent and any stack.

**Works with:** skill-folder agents, AGENTS.md, Cursor, GitHub Copilot, Gemini, Windsurf, and chat-only tools.

---

## Highlight: the open-source UI/UX skill for every agent

One skill, any agent. No lock-in, no account, no references to anyone's brand. Install it once and every agent you use designs with the same standards.

---

## What it helps your agent do

- **Understand the person first.** Map expectations, likely actions, failure reactions and recovery before any pixels.
- **Choose a distinct direction.** Avoid generic layouts and explain design choices for the audience.
- **Build complete product flows.** SaaS, dashboards, settings, onboarding, forms, billing and roles.
- **Get the details right.** Cards that group one thing, the right loader for each wait (skeleton, spinner, progress), icons in their usual places, copy buttons on every code block, clean fonts.
- **Check the result.** Static audit, rendered browser tests and flow tests for accessibility and usability.
- **Respect your stack.** Detect frameworks and design systems, then extend them.
- **Use the agent's own browser first.** Many agents have built-in browser control; the skill uses it, and falls back to its own headless test only when none exists.

---

## See it in action (demos)

| Demo | Shows |
|---|---|
| Showcase | Loaders lab, card and row layouts, copy buttons, icons, Expectation Table, tools |
| SaaS dashboard | Skeleton loading, table, filters, optimistic actions with undo, empty state, validated dialog |
| Landing page | Clear hero, proof, pricing cards with aligned buttons, FAQ, mobile-first layout |

Every demo passes the skill's own rendered test with 0 errors.

---

## Run the tools

```
npx anogre-ui-ux route "build a billing settings page" --detect .
npx anogre-ui-ux audit .
npx anogre-ui-ux test index.html
```

Route and audit use Python 3. Browser tests also need Playwright and Chromium. The static audit is a fast first pass, not a substitute for testing with real users and assistive technology.

---

## What is inside

- `SKILL.md` and `AGENTS.md`: the workflow, and a self-contained version for tools that read agent instructions.
- `references/`: 18 focused guides on behavior, SaaS, components, cards and loading, icons and type, motion, composition, inclusion, stacks and testing.
- `scripts/`: task router, static audit, optional Playwright UX tests.
- `assets/`: starter tokens, accessible components, copy-button script.
- `demo/`: showcase, SaaS dashboard and landing page.
- `evals/`: prompts, rubric and fixtures.

---

## FAQ

**Does it only work for websites?** No: SaaS, web apps, landing pages, dashboards and mobile apps.

**Will it fight my design system?** No. It detects your stack and extends what you have.

**Is it manipulative?** No. Psychology serves the user's goal; dark patterns are refused.

**Is it free?** Yes. MIT. Contributions welcome.

---

## Contributing and license

Contributions to code, docs, tests and design are welcome. Add a regression fixture for a real UI pattern, improve an example, or test the guidance on another framework or agent. MIT licensed.
