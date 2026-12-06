# Anogre Ultimate UI/UX

![Anogre Ultimate UI/UX logo](assets/logo.svg)

**Build interfaces people can use—not just screens that look finished.**

AI-generated interfaces can look polished while missing users' needs, accessible interactions, and the states that make a product reliable. Anogre gives your AI agent a practical process to understand the task, make clear design decisions, build with your existing stack, and check its work.

[Product page](https://anogre.com/products/ultimate-ui-ux) · [npm package](https://www.npmjs.com/package/anogre-ultimate-ui-ux) · [GitHub repository](https://github.com/Anugrah-Jacob/anogre-ultimate-ui-ux)

## Get started

```sh
npm i anogre-ultimate-ui-ux
npx anogre-ui-ux init
```

Then ask your agent to build or improve an interface. The installer supports skill-folder agents, `AGENTS.md`, Cursor, Copilot, Gemini, and other tools. See [INSTALL.md](INSTALL.md) for all options.

The unscoped npmjs package is the ready-to-use install. A separate scoped GitHub Packages release is configured; it will be available after the repository's GitHub Actions publishing workflow runs. See [INSTALL.md](INSTALL.md#github-packages-optional) for details.

## What it helps your agent do

- **Understand the person and task first:** map expectations, likely actions, failure reactions, and recovery.
- **Choose a distinct direction:** avoid generic layouts and explain design choices for the intended audience.
- **Build complete product flows:** use guidance for SaaS, forms, dashboards, settings, onboarding, and more.
- **Check the result:** run static audits and optional browser and flow tests for accessibility and usability.
- **Respect your stack:** detect existing frameworks and design systems, then extend them instead of replacing them.

## Run the tools

```sh
npx anogre-ui-ux route "build a billing settings page" --detect .
npx anogre-ui-ux audit .
npx anogre-ui-ux test index.html
```

The route and audit tools use Python 3. Browser tests additionally need Playwright and Chromium. The static audit is a fast first pass, not a substitute for testing with real users and assistive technology.

## Project contents

- `SKILL.md` and `AGENTS.md`: the workflow and a self-contained version for tools that read agent instructions.
- `references/`: 17 focused guides on behavior, visual design, accessibility, product patterns, typography, and technology stacks.
- `scripts/`: task router, static HTML/CSS audit, and optional Playwright UX tests.
- `assets/`: starter design tokens, accessible components, and the Anogre logo.
- `evals/`: evaluation prompts, rubric, and test fixtures.

## Contributing

Contributions to code, docs, tests, and design are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) to set up the project and run checks. New contributors can start with [a good first issue](https://github.com/Anugrah-Jacob/anogre-ultimate-ui-ux/issues/1), or browse [good first issues](https://github.com/Anugrah-Jacob/anogre-ultimate-ui-ux/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) and [help wanted](https://github.com/Anugrah-Jacob/anogre-ultimate-ui-ux/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22).

Useful first contributions include adding a regression fixture for a real UI pattern, improving an install or command example, and testing guidance against a different framework or agent.

Please follow our [Code of Conduct](CODE_OF_CONDUCT.md). Bugs, ideas, and questions can be filed in [GitHub Issues](https://github.com/Anugrah-Jacob/anogre-ultimate-ui-ux/issues).

## License

MIT. See [LICENSE](LICENSE).
