# Anogre Ultimate UI/UX

An open-source skill that makes any AI agent build real, usable SaaS products and websites: intent-first UX, a model of user behavior and expectations, committed visual identity (no generic AI look), accessible and fast code, and UX tests the agent can run itself.

## What is inside

- `SKILL.md`: the router and operating procedure (selector, priority ladder, behavior model, 8 phases, test levels, checklist).
- `references/`: 18 on-demand parts (cards and loaders, (icons and fonts, behavior, SaaS, page templates, components, identity and anti-slop, composition and color, motion, context and inclusion, stack adapters, agent UX testing, principles, visual system, product patterns, web platform, mobile and data, process). `references/index.json` maps them.
- `scripts/route.py`: part selector. Scores your task, prints the mode, detected stack and the few references to load (saves tokens).
- `scripts/audit.py`: static audit for HTML/CSS (accessibility, semantics, responsiveness, slop tells).
- `scripts/uxtest.py`: rendered tests with Playwright (overflow, tap targets, contrast, keyboard walk, 200% text, reduced motion, dark mode, CLS/LCP, screenshots) and flow tests from JSON.
- `assets/tokens.css`, `assets/components.css`, `assets/enhance.js`: starter tokens, accessible components, and automatic copy buttons on code and command blocks.
- `demo/`: a showcase site plus a SaaS dashboard and a landing page built only with the skill (each `demo/*.html` is one self-contained file; edit `demo/src/` and run `python3 scripts/build-demo.py`).
- `evals/`: prompts, rubric and fixtures to regression-test the tooling.
- `AGENTS.md`: everything merged into one file for tools without skill folders.

## Works with any agent and stack

Plain Markdown plus Python 3 standard library (Playwright only for rendered tests). The skill detects the project's stack and design system first and translates tokens to it (web frameworks, Tailwind, component libraries, server-rendered, React Native, Flutter, SwiftUI, Compose, .NET).

## Quick start

1. Install (see `INSTALL.md`).
2. Ask your agent for any UI task. It routes, writes an intent brief and Expectation Table, builds from tokens, then tests.
3. By hand: `python3 scripts/route.py "your task" --detect .`, `python3 scripts/audit.py .`, `python3 scripts/uxtest.py index.html`.

## Contributing

Issues and pull requests welcome. Add a failing fixture to `evals/fixtures` with every new audit rule, and keep guidance concrete, testable and short.

## License

MIT. See `LICENSE`.
