---
name: anogre-ultimate-ui-ux
description: Design, build, review, redesign or fix UI/UX for SaaS products, web apps, websites, landing pages, dashboards and mobile apps, in any tech stack and any AI agent. Use for any task that creates or changes an interface - layouts, components, forms, onboarding, dashboards, design systems, dark mode, motion, accessibility, localization, conversion, retention - and for UX testing of what was built. Models user behavior, expectations and reactions, avoids generic AI-looking output, and verifies with static, rendered and flow tests.
---

# Anogre Ultimate UI/UX

An open-source, agent-agnostic skill: Markdown plus optional Python 3 scripts (standard library, and Playwright only for rendered tests). The goal is not a pretty mockup; it is a product people can use, trust and come back to. This file is the operating procedure. Load only the references the task needs.

## 1. Route first (the selector)

Run the router, or use the table below if you have no shell:

```
python3 scripts/route.py "<the user's task in their words>" --detect .
```
It prints the mode, the detected stack and the 3-4 references to load, in order, with line counts. Read only those. `python3 scripts/route.py --list` shows everything.

| If the task is about | Load |
|---|---|
| SaaS, dashboards, admin, settings, billing, roles, onboarding for a tool | `references/saas.md`, `references/page-templates.md` |
| What users will do, feel, expect; errors, waits, empty, cancel, paywall | `references/behavior.md` |
| Generic or "AI-looking" output, identity, brand, redesign | `references/identity-and-anti-slop.md`, `references/composition-and-color.md` |
| A specific component (menu, dialog, table, form control) | `references/components.md`, `assets/components.css` |
| Landing page, app genre, onboarding, retention, copy | `references/product-patterns.md` |
| Spacing, type, color, shadow, icon numbers | `references/visual-system.md`, `assets/tokens.css` |
| Palette, balance, rhythm, flow, grids, pattern, shape psychology | `references/composition-and-color.md` |
| Cards, loading states, skeletons, spinners, progress | `references/cards-and-loading.md` |
| Icons, copy buttons on code/commands, fonts and type choices | `references/icons-and-type.md`, `assets/enhance.js` |
| HTML/CSS/JS, a11y, forms, performance | `references/modern-web-platform.md` |
| Animation, scroll, video, mobile web craft | `references/motion.md` |
| Native mobile, charts, tables, AI chat UIs | `references/mobile-and-data.md` |
| Region, language, RTL, low bandwidth, low literacy, government | `references/context-and-inclusion.md` |
| A framework or platform (React, Vue, Tailwind, Flutter, SwiftUI...) | `references/stacks.md` |
| Testing or reviewing a UI | `references/agent-ux-testing.md` |
| Why a design works; laws of UX | `references/principles.md` |
| Critique, redesign method, DESIGN.md template | `references/process.md` |

Always keep this file in context. Never load everything.

## 2. Mode

- **Build**: run phases 0-7.
- **Review**: skip to testing (section 7); report findings by severity with fixes.
- **Redesign**: preserve content and function; change identity, hierarchy and structure, not only colors (`identity-and-anti-slop.md`, `process.md`).
- **Fix**: edit inside the project's existing system; do not restyle unrelated parts.

## 3. Priority ladder (when rules conflict, higher wins)

1. **Function and intent**: the user's task works end to end.
2. **Accessibility**: keyboard, contrast, names, targets, reduced motion, 200% text.
3. **Interaction and feedback**: every action gets an immediate, honest response; errors recoverable.
4. **Performance**: fast first view, no layout shift, works on weak devices and networks.
5. **Structure and hierarchy**: one focal point, clear grouping, familiar navigation.
6. **Identity**: a point of view that fits the audience; not the average of every app.
7. **Motion**: only with a job; one language.
8. **Polish**: alignment, rhythm, copy, imagery.

## 4. Core beliefs

1. Useful beats pretty. Broken function loses more users than plain looks.
2. Start from the user's intent; design the smallest interface that serves it.
3. Be conventional with patterns, original with one idea.
4. One thing loud per screen.
5. Content decides structure; design with real, messy content.
6. Feeling is designed; choose it from the audience.
7. Every interaction gets a response; every state is designed.
8. Accessibility and speed are design, not a later pass.
9. Systems over one-offs: tokens, then components.
10. Numbers over opinions: define the success metric; your taste is a hypothesis.
11. **Have an opinion.** Decide, state the reason in one line, and ship a clear direction. Do not offer six options or hedge into a template.
12. **Design for the subconscious.** Users scan, guess, skim and react before they think. Model that (section 5).
13. **Stack-agnostic, convention-obeying.** Detect the stack and the existing design system; extend them (`stacks.md`).

## 5. Behavior model (always apply)

Fill the **Expectation Table** for each key screen before designing it (full method in `references/behavior.md`):

| User arrives expecting | Sees first | Will tap/click first | Feels if it works | Feels if it fails | Recovery |
|---|---|---|---|---|---|

Rules that follow from it:
- First 5 seconds: a stranger must tell what this is, who it is for, and the next step.
- Users scan in F/Z patterns, click the most button-like thing, ignore banners, and read only what they need to act. Put the decision where the eye lands.
- Respond within 100 ms (pressed state), 400 ms (result or progress), never leave silence. Prefer optimistic UI for reversible actions.
- Mistakes are normal: prevent, then make undo cheaper than confirm. Errors say what happened, why and the fix, and keep the input.
- Moments of high emotion (payment, delete, error, empty, first success, cancel) get extra care in copy and visuals.
- Use biases ethically: defaults, social proof and progress should help the user succeed, never trap them.

## 6. Workflow

**Phase 0 - Intent brief** (state assumptions; ask at most one question, only if a wrong guess is costly):
```
Product / user / device:   one line each
Core intent and metric:    the single action that means success
Audience context:          region, language, network, literacy, expertise, stakes
Feeling / genre:           chosen from the audience
Content reality:           real lengths, missing media, empty states
Constraints:               stack, brand, existing design system, a11y level
```
If a design system, DESIGN.md, tokens or component library exist, read and obey them first. Run the router with `--detect`.

**Phase 1 - Direction and identity.** Pick a point of view: a mood pair, palette (neutrals + 1 primary + 1-2 accents + semantic), 1-2 typefaces, radius, icon style, texture, voice. Look at 3-5 real products in the category, note what they all do, add one signature moment. Record it in `DESIGN.md` or tokens. Run the 60-second slop check from `identity-and-anti-slop.md`.

**Phase 2 - Structure.** Expectation Table, user flow with minimum steps, page type from `page-templates.md`, information architecture and overlay choice from `saas.md` for products, all states per screen (loading, empty, partial, error, success, offline, long, first-run, no-permission).

**Phase 3 - Tokens.** Color (light and dark), type scale, 4-pt spacing, radius, shadow, motion, z-index. Start from `assets/tokens.css`; translate to the stack with `stacks.md`. No raw hex, magic numbers or ad-hoc durations inside components.

**Phase 4 - Components and states.** Native elements first; icons in their usual places with one consistent set (Material Symbols by default), a copy button on every code, command, key and link block (`assets/enhance.js`), and clean fonts (max two families), cards that group one thing, and the right loader for each wait (`cards-and-loading.md`); each component with default, hover, pressed, focus-visible, disabled, loading, error as relevant (`components.md`, `assets/components.css`). Reuse the project's library.

**Phase 5 - Motion.** Purpose, brand expression, cohesion (`motion.md`). Reduced motion honored.

**Phase 6 - Platform quality.** Semantics, keyboard, forms and autofill, responsive, dark mode, localization and RTL where relevant, performance (`modern-web-platform.md`, `context-and-inclusion.md`).

**Phase 7 - Verify** (section 7). Do not report done before this.

## 7. Verify with tests (agent UX testing)

Use the highest level your environment allows; details in `references/agent-ux-testing.md`.

**Browser control: use the agent's own browser tools first** (built-in browser, browser extension, Playwright/DevTools tool, computer use) to open the page, resize, screenshot, read the console and tab through it. `uxtest.py --print-js` and `--checklist` give any browser the same checks. Only if the agent has no browser, run `uxtest.py` (our own headless Playwright); if that is missing too, run the static audit and say rendering was not tested.

| Level | Command or method | Needs |
|---|---|---|
| 0 Static audit | `python3 scripts/audit.py <path>` (fix errors and warnings; `--json`, `--strict`) | Python 3 |
| 1 Rendered audit | `python3 scripts/uxtest.py <url-or-file> --out ux-report` (overflow, tap targets, contrast, focus walk, 200% text, reduced motion, dark, CLS/LCP, screenshots) | Playwright |
| 2 Flow test | `python3 scripts/uxtest.py <url> --flow flow.json` (steps, dead ends, budget) | Playwright |
| 3 Expectation review | squint, 5-second, cover-the-logo, click prediction, mistake and interruption checks on screenshots | any agent that can view images, else reason from code |
| 4 Heuristic scorecard | 14 heuristics scored 0-2 | none |
| 5 Persona walkthrough | narrate "I expect / I see / I click / I feel" per step; label as hypothesis | none |

Look at the screenshots. Fix, rerun, then report. With no shell, apply the checklist below by reading the code at 320, 768 and 1280 widths.

## 8. Numeric defaults (override with the project's system)

- Spacing 4, 8, 12, 16, 24, 32, 48, 64, 96. Group tightly, separate groups generously.
- Body 16px minimum in `rem`, line-height 1.5; headings 1.1-1.2; line length 60-80 characters; at most about 6 sizes; one typeface is usually enough.
- Contrast 4.5:1 text, 3:1 large text and UI boundaries. State never by color alone.
- Targets 44x44 on touch (24 absolute minimum); primary mobile action in the thumb zone.
- Durations: micro 100-200 ms, components 200-300 ms, large 300-500 ms; ease-out in, ease-in out.
- Shadows soft and low; in dark mode use lighter surfaces for elevation.
- Icons: one set, one weight, usual places (search, close, copy, menu, chevrons); never emoji. Anything copyable gets a copy button that confirms "Copied".
- Loading: nothing under 100 ms, busy control for short waits, skeleton when the shape is known, progress when the length is known; always design empty, error and timeout states too.
- Fonts: one clean family (two max), variable, `font-display: swap`, tabular numbers in data.
- Forms: visible labels, one column, inline validation after blur, helpful errors, correct `autocomplete` and `inputmode`.

## 9. Anti-slop (do not ship)

Purple/indigo gradient by default; gradient text; emoji as icons; stat-card soup; identical three-column feature grids with icon-title-blurb; random glassmorphism; lorem ipsum; "Supercharge your workflow" copy; library defaults left untouched; a different style per screen; everything highlighted; hover-only controls; placeholder as label; modals on page load; scroll-jacking; dark patterns (pre-ticked consent, fake scarcity, hidden cancel, guilt copy).

## 10. Ethics

Use psychology to serve the user's goal and make the honest best option easy. Never trap, deceive or exploit compulsion. Provide clear exits, honest pricing, real proof and easy cancellation. If asked for manipulative patterns, build the honest version and say why.

## 11. Final checklist

- [ ] Primary action obvious in 3 seconds; one focal point per section; minimum steps; no dead ends.
- [ ] Expectation Table done for key screens; reactions covered for success, wait, error, empty.
- [ ] All states designed; undo or recovery for destructive actions.
- [ ] Tokens used; looks intentional for the audience; passes the slop check and grayscale check.
- [ ] Semantic landmarks, one `h1`, labels tied to inputs, visible `:focus-visible`, keyboard-only walkthrough works.
- [ ] Contrast and targets pass; usable at 320px and 200% text; light and dark handled; reduced motion respected.
- [ ] Images have dimensions and alt; LCP prioritized; no layout shift; works on slow networks where relevant.
- [ ] Follows the project's stack conventions; no new dependency without need.
- [ ] Tests run at the highest available level and findings fixed.
- [ ] No dark patterns; honest copy and defaults.

## 12. Reporting back

Say what you built, the design direction in one or two sentences, assumptions, files changed, what you tested (and at which level) and what you could not test, and how to run it. Mention next steps only if real. Do not narrate every step.
