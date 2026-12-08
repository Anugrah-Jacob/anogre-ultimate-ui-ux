# UI/UX testing for agents

Agents should verify what they build the way a careful user and a QA engineer would: statically, in a real browser, through flows, and against behavior expectations. Do these in order. Stop and fix after each level.

## Level 0: Static audit (seconds)

```
python3 scripts/audit.py <path>
```
Fix all errors and warnings. Covers semantics, labels, alt, viewport, focus-outline removal, `px` fonts, reduced-motion, fixed heights, plus slop tells (gradient text, default indigo, emoji icons, lorem ipsum).

## Browser strategy (use the agent's own browser first)

Many agents ship their own browser control (a built-in browser pane, a browser extension, a Playwright or DevTools tool, computer use). **Prefer those. Fall back to our own tooling only when none exists.**

1. **Agent's own browser available**: open the page there, resize to 320, 375, 768 and 1280 wide, take screenshots, read the console and failed requests, tab through the page by keyboard, set `prefers-reduced-motion` and dark scheme if the tool allows, and click through your flow. For numeric checks, run our in-page script in that browser:
   `python3 scripts/uxtest.py --print-js` prints a JavaScript function (overflow, tap targets, contrast, tiny text, image dimensions, first-view buttons). Evaluate it with the browser's JS tool and read the JSON.
   `python3 scripts/uxtest.py --checklist` prints the manual steps.
2. **No browser tool, but a shell and Playwright**: run `python3 scripts/uxtest.py <url-or-file>` (headless Chromium, no tool needed).
3. **Neither**: run `scripts/audit.py` and read the code at each breakpoint; say plainly that rendering was not tested.

Always say which path you used in the report.

## Level 1: Rendered audit (needs a browser)

```
python3 scripts/uxtest.py <url-or-file> [--out ./ux-report] [--viewports 320,375,768,1280]
```
Requires Python Playwright with Chromium (`pip install playwright && playwright install chromium`). If no browser exists, use Level 0 plus manual review of code at each breakpoint.

What it checks per viewport:
- horizontal overflow; console errors; failed requests; page weight hints
- **tap targets** below 24 px (error) or 44 px (warning) for interactive elements
- text smaller than 12 px; **contrast** of text against its effective background (ratio and large-text threshold)
- images without dimensions (layout-shift risk); CLS and LCP measured
- **keyboard walkthrough**: tab through interactive elements, record order, flag elements with no visible focus indicator, flag focus traps and unreachable controls
- **200% text scale** pass: overflow or clipped text
- **reduced motion** pass: running animations when `prefers-reduced-motion: reduce`
- **dark scheme** pass: unchanged background or contrast failures
- **first-view behavior**: primary call to action visible without scrolling, number of competing calls to action in the first viewport (more than 3 flags "too many loud things"), amount of text in first view
- screenshots saved for each viewport and state (look at them: this is the visual review)

## Level 2: Flow tests (the UX part)

Write a flow file describing what a user does, then run:

```
python3 scripts/uxtest.py <url> --flow flows/signup.json
```
Flow file:
```json
{
  "name": "Sign up and reach first value",
  "viewport": [375, 667],
  "steps": [
    {"do": "goto", "url": "/"},
    {"do": "click", "text": "Get started"},
    {"do": "fill", "label": "Email", "value": "test@example.com"},
    {"do": "click", "role": "button", "text": "Continue"},
    {"do": "expect", "text": "Welcome"}
  ],
  "budget": {"max_steps": 6, "max_seconds": 60}
}
```
Reports: steps completed, clicks and keystrokes, dead ends (a step that fails or leaves no feedback), time per step, console errors during the flow, and whether the budget was met. Test the core flow, the error path (invalid input, empty required field), and the recovery path (retry after error keeps input).

## Level 3: Expectation review (the subconscious UX part)

For each key screen complete the Expectation Table (`references/behavior.md`, section 6). Then answer by looking at the screenshots:
1. **Squint test**: blur or shrink the screenshot. What is seen first, second, third? Is that the intended order?
2. **Five-second test**: what would a stranger say this product is, who is it for, and what to do next? If you cannot answer from the screenshot alone, the first view fails.
3. **Cover-the-logo test**: does it still look like *this* product?
4. **Click prediction**: where would an impatient first-time user click first? Is it safe and right?
5. **Reaction check**: for each action, is there a response within 100 ms, a result, and a next step? What does the user feel if it fails?
6. **Interruption check**: refresh, go back, lose connection, resume tomorrow. Does state survive?
7. **Mistake check**: type something wrong, leave a field blank, delete accidentally. Is recovery cheap and calm?
8. **Trust check**: any sloppy details (misalignment, broken images, placeholder copy, inconsistent styles) near money or personal data?

## Level 4: Usability heuristics scorecard

Score each 0 (fails), 1 (partial), 2 (good); fix anything below 2 in the core flow.

| # | Heuristic |
|---|---|
| 1 | System status visible (loading, saved, progress, where am I) |
| 2 | Language matches the user's (plain words, their terms) |
| 3 | User control: undo, cancel, back, escape hatches |
| 4 | Consistency: same thing looks and behaves the same |
| 5 | Error prevention: constraints, defaults, confirmations only where needed |
| 6 | Recognition over recall: options visible, labels clear |
| 7 | Flexibility: shortcuts, bulk actions, density options for experts |
| 8 | Minimal design: no extra elements; one primary action |
| 9 | Helpful errors: plain language, cause, fix, input preserved |
| 10 | Help available in context: tooltips, empty states, docs |
| 11 | Accessibility: keyboard, contrast, screen reader names, reduced motion |
| 12 | Performance felt: fast first view, optimistic UI, no layout shift |
| 13 | Trust and honesty: no dark patterns, clear pricing and data use |
| 14 | Emotional fit: tone and visuals match the audience and moment |

## Level 5: Human or simulated user test (when possible)

- Five real users, hand over the device, say nothing, note hesitation; fix; repeat.
- When no humans are available, run an agent persona walkthrough: describe the persona (goal, device, knowledge, patience), then narrate each step as that persona *before* looking at the next screen: "I expect... I see... I click... I feel...". Where the persona predicts something the screen does not deliver, you found a UX defect. Persona examples: impatient first-timer on a phone; careful accountant on desktop; screen-reader user; user on a slow network; non-native speaker.
- Treat simulated results as hypotheses; label them as such in reports.

## Report format

```
# UX test report: <product / page>
Scope & assumptions:
Environment: viewports, browsers, themes, network
Summary: pass / needs work (counts of blockers, majors, minors)

Findings (most severe first)
- [Blocker|Major|Minor|Polish] <what> | where (viewport/step) | evidence (screenshot/path) | user impact (reaction) | fix

Expectation table highlights:
Heuristic scorecard: n/28
What passed:
Next actions:
```

Severity: **Blocker** stops the core task or excludes users; **Major** causes errors, confusion or distrust in the core flow; **Minor** friction outside the core flow; **Polish** craft details.

## Regression discipline

Keep flow files and a screenshot baseline in the repo (`ux/flows`, `ux/baseline`); rerun after UI changes; treat new overflow, contrast failures, console errors and lost focus indicators as failing tests.
