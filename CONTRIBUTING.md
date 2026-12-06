# Contributing

Thanks for helping make Anogre more useful. Code, documentation, examples, tests, accessibility feedback, and design contributions are all welcome.

## Before you start

- Search existing issues and pull requests so work is not duplicated.
- For a substantial change, open an issue first to agree on the problem and scope.
- For small fixes and documentation improvements, a pull request is welcome.
- Be respectful and follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Local setup

Requirements: Node.js 16 or newer and Python 3.8 or newer. The core scripts use the Python standard library. Playwright is optional and only needed for rendered browser tests.

```sh
git clone https://github.com/Anugrah-Jacob/anogre-ultimate-ui-ux.git
cd anogre-ultimate-ui-ux
node bin/cli.js --help
```

## Checks

Run the relevant checks before opening a pull request:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/audit.py evals/fixtures/good.html
python3 scripts/route.py "build a SaaS billing settings page" --json
npm pack --dry-run
```

If you change the audit rules, include or update a fixture in `evals/fixtures/` and run the matching regression cases described in `evals/evals.md`. If you change the CLI, verify its help and the affected command. If you change user-facing guidance, check that examples and command names match current behavior.

## Pull requests

- Keep changes focused and explain the user problem they solve.
- Describe observable behavior changes and any limitations.
- Include tests or fixtures for behavior changes.
- Update related documentation when commands or features change.
- Do not include credentials, tokens, generated caches, or unrelated formatting changes.

Maintainers aim to acknowledge issues and pull requests when available; response time can vary. A clear reproduction or a small, tested change helps review move faster.
