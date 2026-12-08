# Anogre Ultimate UI/UX (single-file edition)

All guidance in one file for tools without skill folders. References appear below as Parts; wherever the text says "load references/x.md" read Part "x" here. Scripts (`route.py`, `audit.py`, `uxtest.py`) are optional; if you have no shell, skip them and apply the checklists by hand.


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


---

<!-- Part: behavior (references/behavior.md) -->

# User behavior, expectations and reactions

Good UX designs for what people do before they think. Users decide in milliseconds, act on habit and expectation, rarely read, and react emotionally to anything that breaks their prediction. Design the *reaction*, not just the screen.

## 1. What users do automatically

- **Judge in ~50 ms.** The first view sets a quality and trust verdict that later content rarely changes. Above-the-fold polish, clarity and relevance matter most.
- **Scan, do not read.** Eyes jump to large, high-contrast, isolated things, then headings, then the first words of lines. Layouts are scanned in an F-pattern (text-heavy) or Z-pattern (sparse, marketing). Put the point in the first 2-3 words of headings, labels and links.
- **Brightness beats hue.** The eye catches differences in lightness faster than differences in color. Two colors with equal brightness look the same weight; neon text on a saturated background is unreadable.
- **Satisfice.** People click the first option that seems good enough, not the best. Make the right option the first reasonable one.
- **Muddle through.** People never read instructions, guess, and keep going until something breaks. Interfaces must be forgiving of guesses (undo, clear errors, safe defaults).
- **Click first, think later.** If something looks clickable they click it; if it does not respond, they click again and then assume it is broken.
- **Ignore anything that looks like an ad or boilerplate** (banner blindness): full-width promo strips, cookie bars, generic badge rows, stock-looking art.
- **Follow visual direction.** Faces look at things, arrows, lines, roads and edges steer the eye. Gaze direction in photos steers attention toward or away from your CTA.
- **Stay on the paved path.** The preselected, largest, first or already-playing option wins. Anything off the path costs effort.
- **Rely on habit.** Spent most of their time elsewhere, so they expect your product to behave like others (Jakob's law).
- **Feel first, rationalize later.** Emotion (trust, anxiety, delight, irritation) is set before reasoning and colors it.

## 2. The expectation contract

Every element makes an implicit promise. Break it and users feel doubt, even without knowing why.

| Element | Expected behavior | Violation reaction |
|---|---|---|
| Logo | goes home | lost, distrust |
| Underlined / colored text | link, opens in same tab | surprise if new tab or no navigation |
| Button | does something now, visibly | click again, rage clicks |
| Primary button | the main, safe, forward action | wrong action, fear of clicking |
| Chevron / arrow | expands or points to where content appears | confusion if direction contradicts |
| Back button | returns to previous state with scroll/filters kept | feeling of loss, anger |
| Form submit | confirmation + what happens next | resubmits, anxiety about payment or data |
| Hover | reveals more, never required to proceed | locked out on touch |
| Toggle / switch | applies immediately | forgets to press Save |
| Trash / delete | recoverable, or asked first | panic if irreversible without warning |
| Loading | something is happening; time estimate for long waits | assumes freeze, leaves |
| Search | forgives typos, shows results fast, never empty without help | concludes the product lacks the item |
| "Free" | no card, no surprise | feels tricked, never returns |
| Cancel | works as easily as sign-up | resentment, chargebacks, public complaints |

Response-time expectations: about 100 ms feels instant; up to ~1 s keeps the flow of thought; over ~10 s attention is lost (show progress, allow leaving). Work slower than a second needs visible feedback; slower than three seconds needs progress.

## 3. Moment-by-moment reaction map

For each moment ask: *What is the user silently asking? What do they expect? How do they feel if it fails? What does the design do about it?*

| Moment | Silent question | Design response |
|---|---|---|
| Landing | "Is this for me? Can I trust it? What do I do?" | specific headline naming the audience and outcome, real imagery of the audience, one CTA, proof within view |
| First scroll | "Is there more worth my time?" | visible peek of next section, no fake bottom (hard background break), alternating rhythm |
| Hover / focus | "Is this clickable? What will happen?" | cursor, state change, tooltip for icons |
| Click | "Did it work?" | response within 100 ms (press state), then outcome |
| Form field focus | "What do they want, and why?" | clear label, example/hint, correct keyboard, justification for sensitive fields |
| Typing error | "Did I break it?" | validate after leaving field, not on first key; explain how to fix; keep what they typed |
| Submit | "Is it safe? What happens next?" | disable duplicate submits, show progress, confirm with outcome and next step |
| Waiting | "Is it stuck?" | skeletons, progress, optimistic UI, never blank |
| Error | "Is it my fault? Is my data safe?" | plain language, no blame, say data is safe if true, offer retry and alternative, keep input |
| Success | "Now what?" | confirm, then offer the single most useful next action (peak-end) |
| Empty state | "Did something break or is it just new?" | explain, one action, sample data or template |
| Delete / destructive | "Can I undo?" | prefer undo toast over confirm dialogs; confirm only when truly irreversible; name the thing being deleted |
| Paywall / limit | "Am I being trapped?" | show value used, price clearly, let them keep their data, no surprise blocks mid-task |
| Sign-up wall | "Why should I give you my email?" | let people explore first (guest/preview), ask late, ask little, offer provider sign-in |
| Permission prompt | "Why do you need this?" | ask in context after a gesture, state the benefit, handle "no" gracefully |
| Notification | "Is this for me, and is it useful?" | specific, timely, tied to their action; easy to tune or silence |
| Returning after absence | "Where was I?" | restore state, show what changed, resume the interrupted task (unfinished tasks are remembered) |
| Cancel / leave | "Can I leave easily?" | clear path, honest options (pause, downgrade), export data |

## 4. Cognitive biases as design tools (use honestly)

- **Loss aversion.** Losses weigh more than gains. Show what is saved or kept ("your 3 projects stay") rather than threatening loss. Never invent urgency.
- **Default / status quo.** People keep what is preselected. Preselect what you would recommend to a friend.
- **Anchoring and comparison.** The first number frames the rest; arrange plans so the best-value option is judged fairly.
- **Goal-gradient.** Effort increases as the goal nears. Show progress and start progress bars partially filled when earned.
- **Endowment and investment.** People value what they have set up. Let them personalize early (profile, preferences, saved items); make export easy so it is not a trap.
- **Choice overload (Hick).** More options slow decisions. Offer 3-5 meaningful options plus a recommended one.
- **Commitment ladder.** Small yes first (pick a topic, press one button), bigger asks later.
- **Reciprocity.** Give value before asking (free preview, useful output).
- **Social proof, authority.** Place real proof at the moment of doubt, near the action.
- **Curiosity gap and Zeigarnik.** Unfinished things pull people back: checklists, drafts, "2 of 5 done". Do not manufacture anxiety.
- **Peak-end.** Craft the best moment and the final moment of every flow.
- **Variable reward.** Unpredictable positive moments keep people engaged; use for delight, not compulsion.
- **Framing.** "Save 20%" vs "Lose 20%": choose honest framing consistent with the facts.

Hard line: if a tactic works only because the user does not notice it, or hurts them when noticed, do not use it.

## 5. Emotional context

Adjust tone, density and pacing to the user's state.

- **Anxious** (money, data, health, legal): calm layout, explicit confirmations, plain language, visible security and undo, no surprises, humans reachable.
- **Rushed** (commute, one hand): fewer steps, big targets, resumable work, bottom actions.
- **Frustrated** (after an error or failure): acknowledge briefly, fix quickly, no jokes, no marketing.
- **Curious / exploring**: browsing, previews, related items, no walls.
- **First-time**: guidance, defaults, examples. **Expert**: shortcuts, density, bulk actions, command palette, no hand-holding.
- **Interrupted**: autosave, drafts, restore position.
- **Low-trust / skeptical**: proof, specificity, honest limits, visible policies and contact.

## 6. The Expectation Table (required artifact)

Before building any flow, write this table for each screen or step. It forces prediction of subconscious behavior.

```
Screen / step:
User arrives with intent:                (what they want, in their words)
User expects to see:                     (based on habit and the previous step)
First thing their eye will hit:          (squint test; is it the right thing?)
User will probably do first:             (including the wrong thing)
What they will not notice or read:       (assume this; move key info out of it)
If it fails, they will feel/do:          (confusion, distrust, abandon, rage-click)
Design response:                         (one change that removes the risk)
```

Fill at least the 4 riskiest steps of a flow: first view, first action, first error, first success.

## 7. Recovery and forgiveness

- Prefer **undo** to **are you sure**. Confirmation dialogs get ignored; undo restores trust.
- Preserve user input on every failure; never clear a form on error.
- Errors say what happened, why if known, and the next step; no codes alone, no blame.
- Autosave long work; warn before leaving unsaved changes only when real changes exist.
- Make mistakes cheap: soft delete, version history, trash with retention, easy cancel.

## 8. Trust micro-signals

People infer trust from small cues: a real address or contact, named people, specific numbers instead of superlatives, consistent alignment and spacing, no broken images or layout jumps, fast load, https, readable policies, no pop-ups before value, consistent brand across steps (especially at payment), and honest limits ("not for X"). Sloppy detail (misalignment, mixed styles, placeholder text) reads as carelessness with their data or money.


---

<!-- Part: saas (references/saas.md) -->

# SaaS and web-app playbook

For products people log into and rely on: dashboards, admin panels, workflow tools, B2B and B2C apps. The aim is a product that is usable on day one, trusted on day thirty and indispensable on day ninety.

## 1. Opinion before pixels

Write answers before prompting or designing (an agent that skips this produces the statistical average):
1. Who opens this, in what situation, and why now?
2. How will they actually use it (daily scan, weekly report, rare setup)?
3. What will they want to know or do next?
4. What are we willing to leave out?
5. What is the one job each screen does?

Features are not pages. Do not turn each requested feature into its own isolated page; design the product around the user's work and how objects relate.

## 2. Activation: first session to first value

- Time-to-first-value is the key metric. Remove every step between sign-up and the product doing something useful.
- Sign-up: email + one provider option, nothing else. Let people explore (guest, demo workspace, sample data) before demanding an account when feasible. Offer an escape to log in because many people land on sign-up by accident.
- Ask only questions that change what you build for them (team size, goal, features needed). Branch on the answers (solo vs team) and skip steps that do not apply.
- **Onboarding builds the product; it does not explain it.** A modal with slides does not improve task success. Instead: ask a few questions, create their first real project with them, pre-fill sensible defaults, and tell them everything is editable later.
- Sequence instead of showing everything: one hint on the most important action, then the next, plus a small checklist. Hints disappear after use and are resumable.
- Empty states are onboarding: explain, offer one action, offer template or sample data.
- Verify email without blocking if possible (gentle reminder), but block only what truly requires it.
- Celebrate the first success (peak), then point to the next valuable step.

## 3. Information architecture

- **Sidebar = spine**: persistent, global items only (primary navigation, workspace/profile switcher, search, notifications). Group links by relevance; each link has recognizable icon + short label; rare items (settings, help) at the bottom; nest only when links grow; always show an active state; support collapse to icons with tooltips; add counts/new chips sparingly.
- **Top bar**: page-level actions and simple navigation (filters, primary action like "Create").
- **Every noun is a link.** Projects, owners, customers, tags navigate to their page. Do not force users back through the sidebar to move between related objects.
- **Preview without leaving**: hover/focus cards show the facts needed to decide (status, owner, due date), not everything.
- **Deep pages** need a back button or breadcrumbs. **Deep-linkable URLs** for every view, filter and tab.
- **Command palette and search** for power users and large products; list recent items.
- **Tabs** add views of related content without bloating the sidebar. Keep to 3-6 tabs; the first is the default.
- Popover content reflects what this user needs here (not what the pattern usually contains). Do not show a user's own email in their own account menu if it answers no question; do show workspace switching if they have several.
- Arrow/chevron direction must match where the panel opens.

## 4. Dashboards and data-heavy screens

- **One thing done well.** Show what matters most to this user's goal at the top (project status, balance, links, alerts). If it needs training to read, it is too complex.
- **Let the data choose the form.** Enumerations become chips; numbers right-align (use tabular numerals); long text truncates with full text on hover/detail; time-based records become timelines or charts; people appear as avatars; inactive rows are dimmed; status color comes from the data (urgent = red), never sprinkled for decoration.
- **Layout**: strict grid, small type scale, tight but legible spacing, 2-column/2-row structure is often enough. A summary row of KPIs with delta vs previous period and a sparkline, then a primary chart, then the table.
- **Charts**: line for trends (grid lines, axis numbers, summary value, range selector); bars for comparisons (sorted, with identifiers like icons/avatars); tooltips on hover with exact values; dim non-hovered series; no unlabeled shapes.
- **Tables**: search, filter, sort, column visibility, saved views, resizable columns, sticky header, row selection with a contextual bulk-actions bar, row actions revealed on hover/focus, keyboard navigation, density control, empty/loading/error states, pagination or "load more".
- **Lists**: separate rows with space, dividers or color; pick one and be consistent.
- **Cards**: border or background, not both loudly; consistent padding; borders read better in dark mode, tinted backgrounds in light mode.
- **Input**: forms in cards or modals; group sections; inline validation.
- **Four building blocks** cover almost every dashboard page: lists/tables, cards, inputs, tabs.
- **Optimistic UI**: apply the change instantly, reconcile with the server, roll back with an error toast if it fails.
- **Invisible UI matters**: copy chips, hover actions, tooltips for icons and ambiguous labels, comment indicators, keyboard shortcuts, resize handles, context menus. List all hidden UI per screen and design it. Place frequent actions explicitly, rare ones progressively (spectrum of explicitness: always-visible button, hover icon, menu item, shortcut).

### Overlay choice

| Use | When |
|---|---|
| **Popover** | simple context, non-blocking, can click away safely (display settings, quick share) |
| **Modal / dialog** | complex but contextual task that must be finished or cancelled (create a link, confirm delete) |
| **Drawer / side panel** | inspect or edit an item while keeping the list visible |
| **New page** | permanent or large content (item detail, long form) |
| **Toast** | non-blocking confirmation or warning that needs no decision; never the only place for an error that blocks the user |
| **Banner** | persistent system state (billing issue, maintenance) |

## 5. Relocate complexity (Tesler's law)

Complexity cannot be removed, only moved: onto the user or into the product. Prefer the product to carry it. Examples: a calendar that shows which weekday the 12th is beats three dropdowns; smart defaults, parsing messy input, auto-detecting timezone and currency, remembering recent choices, bulk operations, import tools.

## 6. Settings, roles, billing

- **Settings**: group by theme (profile, workspace, notifications, security, billing, integrations); searchable if long; edit in place; autosave for toggles, explicit Save for forms; "Danger zone" at the bottom with confirmation naming the thing.
- **Roles and permissions**: show role badges; explain disabled actions ("Only admins can invite") instead of silently hiding; preview what a role can do; protect last admin.
- **Teams and workspaces**: clear switcher, current workspace always visible, invite flow with pending state and resend.
- **Billing**: plan comparison with one recommended plan, monthly/annual honest toggle, usage meters before limits, upgrade prompts in context at the moment of need, visible invoices, failed-payment handling with grace period, one-click cancel, pause or downgrade, export data on exit.
- **Pricing page**: audience-specific tiers, recommended tier highlighted, honest "who this is for/not for", feature differences as rows not paragraphs, FAQ near the decision, proof near CTAs, no hidden fees.

## 7. Notifications and communication

- In-app notification center with read/unread, grouped by object; email digests instead of floods; per-channel preferences; every notification specific and actionable ("Dana commented on Launch plan"); easy mute.
- System messages use banners; transient confirmations use toasts; errors stay visible until resolved.

## 8. Data lifecycle and trust

- Undo, soft delete with trash, version history, audit log for teams.
- Import/export (CSV/JSON), clear data ownership statement, delete account flow that works.
- Show saving state ("Saved", "Saving...", "Offline - will sync"); never lose work on navigation or error.
- Security cues: session management, 2FA, last login, permission prompts explained.

## 9. Performance felt by users

- Skeletons shaped like content, optimistic updates, prefetch likely next views, virtualize long lists, paginate or "load more" for control, keep input responsive during loads, retry gracefully.
- Track load time and interaction response as product KPIs.

## 10. SaaS marketing site

- Hero names the audience and outcome in plain words; real product UI as the hero visual; one primary CTA ("Start free"); secondary "See how it works".
- Proof near CTA (logos of similar customers, numbers with source, short specific quotes from similar roles).
- How it works in 3 steps with large visuals; feature sections with one idea each (not a wall of pills); pricing; FAQ for objections; final CTA.
- Self-serve path visible; demo path for larger customers; sign-up minimal.
- Different sections get different treatments (background, density) while staying one identity.

## 11. Success metrics (define before building)

Activation rate, time-to-first-value, task success and time on task for the core flow, error rate, support tickets per feature, 7/30-day retention, feature adoption, NPS or CSAT with comments. Test with five real users per iteration.


---

<!-- Part: page-templates (references/page-templates.md) -->

# Page templates: proven structures

Start from the structure that matches the job, then apply identity. Each pattern lists sections, responsive behavior and the traps to avoid.

## Dashboards and analytics

| Pattern | Structure | Notes |
|---|---|---|
| **Analytics overview** | global filter bar -> KPI tiles -> main charts -> supporting tables | one filter controls everything; tiles show delta vs previous period |
| **Executive summary** | scorecard with deltas and status colors -> goal-attainment bars -> trend grid -> commentary column | commentary folds below content on narrow screens |
| **Funnel and cohort** | staged funnel with drop-off per step -> cohort heatmap (two axes) | label units; explain color scale |
| **Portfolio / finance** | balance + change tiles -> stacked area of composition over time -> ranked contributors table | ranked table links to details |
| **Project status** | completion indicator -> timeline bars against a "today" marker -> per-owner table -> at-risk list -> burndown | at-risk list first for managers |
| **Service monitoring** | status tiles with sparklines -> multi-series charts with time window switch -> alerts column that scrolls independently | alerts column drops under content when narrow |

## Tables and lists

| Pattern | Structure |
|---|---|
| **Filterable table** | token/query filter bar, saved views, column and grouping options, resizable detail pane |
| **Grouped table** | collapsible groups with counts, query filter, inspector pane |
| **Comparison table** | items as columns, criteria as grouped rows, pinned label column, highlight best-in-row, swappable columns |
| **Tree table** | parent rows roll up child values, arrow-key navigation, sorting within levels, search prunes tree |
| **Inbox / master-detail** | list pane + detail pane with draggable divider; list collapses to stacked rows when narrow; composer stays live |
| **Incident console** | severity-coded rows grouped by status, segmented status filter, detail pane that becomes a bottom sheet on phones |
| **Kanban** | horizontal lanes by status, draggable cards, keyboard-movable alternative, lane counts and WIP limits |
| **Card grid / gallery** | search + filter, uniform cards (media, title, supporting line, price), empty state; masonry for variable-height media |

Rules: totals must indicate when filtered ("partial"); every table needs empty, loading, error and zero-result states; selected rows reveal a bulk actions bar.

## Detail pages

- **Product detail**: gallery + selection column (variants, quantity, primary and secondary actions), collapsible specs below, sticky buy bar on mobile.
- **Order detail**: status header with actions, line items, totals block, activity timeline in the side rail.
- **Work item / record detail**: title with status control, description, checklist, attachments, comments; properties rail (assignee, dates, labels, links).
- **Course / offer detail**: main column (preview, facts, about, syllabus, instructor, reviews, FAQ) with sticky rail for price and start-date choice.

Rules: key facts (price, status, owner) visible without scrolling; sticky action rail on desktop, sticky bottom bar on mobile; related objects linked.

## Forms and wizards

| Pattern | Use when |
|---|---|
| **Single-column form** | short forms (contact, settings); one submit |
| **Two-column with context panel** | form needs persistent guidance or summary |
| **Checkout (single page)** | few fields; sectioned (contact, address, delivery, payment) beside a sticky summary that recalculates |
| **Wizard (horizontal)** | one step at a time with progress track; invalid steps flagged; allow going back |
| **Vertical wizard** | many steps; left step rail, guidance tied to the focused field; rail becomes horizontal stepper when narrow |
| **Inline accordion wizard** | long flows in one column; completed steps collapse into summaries with edit links |
| **Dialog wizard** | 2-4 short steps over the page; pinned actions |

Rules: ask the minimum; one primary action per step; preserve answers; show the running summary first on narrow screens; confirm the total before payment; never clear on error.

## Authentication

- **Card login**: centered form, provider buttons under a divider, links to sign-up and legal.
- **Split login**: form on one half, brand media on the other (media hidden on mobile).
- **SSO login**: email first, then route by domain to the identity provider with password fallback.
- Always: show/hide password, correct `autocomplete`, forgot-password path, no surprising lockouts, errors that do not leak whether an account exists.

## Settings

- **Single scrolling form**: few settings, stacked sections.
- **Panels with section list**: persistent list that swaps the content panel; edit rows in place.
- **Settings dialog**: searchable sections, grouped toggles, live appearance preview, rebindable shortcuts.

## Documentation and content

- **Catalog**: intro banner + category cards.
- **Reference/design docs**: prose alternating with live previews, property tables, do/don't pairs, copyable code.
- **Technical tutorial**: numbered steps with code per step, callouts for prerequisites and next links; sticky outline on desktop.

## Landing and marketing

- **Centered hero** (statement, paired CTAs, full-bleed image), **gallery hero** (headline resolving into an image grid), **asymmetric side hero** (copy against an image collage), **product-UI hero** (headline above real interface).
- Section rhythm: hero -> proof -> how it works -> features -> testimonials -> pricing -> FAQ -> final CTA -> footer; vary section backgrounds and layouts to avoid repetition.

## AI and chat

- **Chat conversation**: message list, inline markdown/code, collapsible tool-call output, composer pinned bottom, side artifact panel that resizes.
- **Chat landing**: centered composer with example prompt chips and capability hints.

## Editors and workspaces

- **Canvas editor**: document tabs, layer rail, zoomable artboard, inspector bound to selection.
- **IDE-like**: resizable collapsible regions (tree, editor, bottom drawer, inspector), persisted layout.
- **File explorer**: drill-down columns with breadcrumb history, list/grid density, metadata pane.
- **Page builder**: blocks/properties side panel beside live canvas, reorderable blocks.

## App shells

- **Side nav shell**: collapsible, resizable left rail with groups, history and search; no top bar needed.
- **Top nav shell**: horizontal bar, items open mega-menus with grouped links and a featured card.
- **Combined shell**: top bar with command search + resizable hierarchy rail.

Shell rules: skip link first; rail state persisted; mobile uses a drawer or bottom tabs; keep the page scrolling inside main so the shell stays put.


---

<!-- Part: components (references/components.md) -->

# Component library: anatomy, variants, states, keyboard, styling

Use native HTML first. Every component below lists what it must do, not a brand look. Styles live in `assets/components.css` (built on `assets/tokens.css`). Style states with attributes (`[aria-expanded="true"]`, `[data-state="open"]`, `:disabled`, `:focus-visible`, `:user-invalid`) so appearance follows real state.

## Universal rules

- States for every interactive part: default, hover, focus-visible, active, disabled, plus loading, selected, invalid where relevant.
- Targets at least 44px tall on touch; label always visible or named via `aria-label`.
- Variants communicate priority, not decoration: **primary** (one per view), **secondary**, **ghost** (low emphasis), **destructive** (red, needs confirmation if irreversible).
- Sizes: sm (32px), md (40px), lg (48px). Default md, lg on mobile primary actions.
- Open/close components animate with `opacity` + small `transform` (120-220ms), disabled under reduced motion.

## Action

| Component | Anatomy and rules | Keyboard / a11y |
|---|---|---|
| **Button** | label, optional leading icon, spinner slot. Variants primary/secondary/ghost/destructive. Loading keeps width, sets `aria-busy`, blocks repeat clicks. | Native `<button>`; Enter/Space. |
| **Icon button** | square, same height as md button, icon 20-24px. Needs `aria-label` and a tooltip. | Native button. |
| **Button group** | joined buttons, shared border, inner radius 0, outer radius kept. Related actions only. | Tab through each; wrap in `role="group"` with a label. |
| **Toggle button** | pressed state clearly different (fill + weight, not color alone). | `aria-pressed`. |
| **Segmented control / toggle group** | one pill container, sliding highlight on selected. Single-select = radio semantics; multi-select = pressed toggles. | Radio group: arrows move + select; Home/End. |
| **Link** | underline in body text; inline icon for external; visited optional. | Native `<a href>`; never fake with div. |
| **Menu / dropdown / more menu** | trigger, popover panel, items (with icon, shortcut hint), separators, group labels, destructive item last. | Trigger Enter/Space/ArrowDown opens; arrows move; type-ahead; Esc closes and returns focus; `role="menu"`/`menuitem`. |
| **Toolbar** | row of grouped controls, title left, primary action right. Dirty state shows Discard + Save. | `role="toolbar"`, roving tabindex, arrows. |

## Form controls

| Component | Anatomy and rules | Keyboard / a11y |
|---|---|---|
| **Field** | label (above), control, hint, error. Error = icon + text + red border; hint and error wired by `aria-describedby`. Mark required in label. | `label for`, `aria-invalid`. |
| **Text input / textarea** | 44px min, 1px border at 3:1 contrast, 2px focus ring, prefix/suffix slots, character count for limits. Textarea auto-grows to a max. | Native; correct `type`, `autocomplete`, `inputmode`. |
| **Number input** | `type="text" inputmode="decimal"` for money/IDs; stepper buttons optional with `aria-label`. | Up/Down adjust. |
| **Checkbox** | 20-24px box, check draws in, indeterminate for parent of partial group, label clickable. | Space toggles; group in `fieldset`. |
| **Radio list** | 2-5 exclusive options, whole row clickable, description line under label. | Arrows move+select; one tab stop. |
| **Switch** | track + thumb, on/off labelled in text ("On"), applies immediately. Not for forms needing Save. | `role="switch"`, Space. |
| **Select / listbox** | native `<select>` by default; custom only when rich options needed (avatars, descriptions). Selected check, disabled options dimmed. | Listbox pattern: arrows, type-ahead, Home/End, Esc. |
| **Combobox / typeahead** | input + popup list, highlighted option, "no results" row, match text emphasized, clear button. | `role="combobox"`, `aria-expanded`, `aria-activedescendant`; arrows, Enter selects, Esc closes. |
| **Multi-select / tokenizer** | chips inside the field with remove buttons, input continues after chips, backspace removes last. | Chips focusable, `aria-label="Remove X"`. |
| **Slider** | track, filled range, thumb 20-24px (44px hit area), value tooltip or label. Range = two thumbs. | `role="slider"`, arrows +/-, Home/End, PageUp/Down. |
| **Date / time / range** | native `type=date/time` first; custom calendar grid with today marker, selected, range band, disabled days. | Grid: arrows by day, PageUp/Down by month, Home/End. |
| **File input / dropzone** | dashed region + button, drag-over state, file list with size, progress, remove, error per file. | Button always works; dropzone is enhancement. |
| **Search / power search** | `<search>` landmark, clear button, recent items, filter chips, result count live region. | Esc clears. |
| **Rich text editor** | toolbar (pressed states), content area with visible focus, keyboard shortcuts listed in tooltips. | Toolbar roving tabindex. |

## Containers and content

| Component | Rules |
|---|---|
| **Card** | one subject, image/title/meta/action; 1px border or soft shadow, not both heavy. Radius = token. Whole card clickable only if it has a single destination (use stretched link, not nested interactives). |
| **Selectable card** | radio/checkbox under the hood; selected = border + check + tint (not tint alone). |
| **Collapsible / accordion / disclosure** | button header with chevron rotating on open, `aria-expanded`, panel animates height or fades. Use `<details>` when possible. |
| **Carousel** | scroll-snap track, visible prev/next, pagination dots as buttons, pause on hover/focus, peek of next item, never auto-advance without pause control. |
| **Avatar / avatar group** | circle, initials fallback, status dot; group overlaps with ring in bg color and "+N" overflow. |
| **Badge / token / chip** | small pill, semantic color + icon or text; removable chip has a labelled close. |
| **Code / code block / kbd** | monospace, copy button with "Copied" confirmation, horizontal scroll with `tabindex="0"`, language label. `kbd` as raised key cap. |
| **Blockquote / citation** | left rule, attribution in `figcaption`. |
| **Empty state** | icon or illustration, one-line reason, one primary action, optional secondary help link. |
| **Timestamp / timer** | `<time datetime>`, relative text with absolute title, locale via `Intl`. |

## Feedback and status

| Component | Rules |
|---|---|
| **Banner** | full width, icon + message + action + dismiss; severity info/success/warning/error; persistent for system state; `role="status"` (or `alert` only for errors). |
| **Toast** | corner stack, 4-6s auto dismiss (longer with action), pause on hover/focus, close button, max 3 visible, never the only place for errors, `aria-live="polite"`. |
| **Info tip / tooltip** | short text only, opens on hover and focus, delay 300ms, dismiss on Esc, never holds essential info or links. |
| **Hover card** | richer preview, opens on hover/focus with delay, stays open when pointer moves into it. |
| **Progress bar** | `<progress>` or `role="progressbar"` with value; determinate when known, indeterminate otherwise; label with percent or step. |
| **Spinner** | only for under ~3s or unknown waits; pair with text for long waits; `aria-busy`. |
| **Skeleton** | match final layout, subtle shimmer (off under reduced motion), announce loading once politely. |
| **Status dot** | color + text or shape; never dot alone. |

## Navigation

| Component | Rules |
|---|---|
| **Top nav** | logo left, 3-6 links, primary CTA right, collapses to menu button under ~768px; `aria-current="page"` on current link. |
| **Mega menu** | panel from trigger, grouped links with headings, optional featured card, opens on click (hover as enhancement), Esc closes. |
| **Side nav** | grouped sections, icons + labels, active item filled, collapsible to icons with tooltips, scrolls independently. |
| **Tab list** | `role="tablist"`, selected underline or pill that animates, panel linked by `aria-controls`; arrows move, Home/End; overflow = scroll or "More". |
| **Breadcrumbs** | `nav aria-label="Breadcrumb"`, ordered list, separators via CSS, current page not a link, collapse middle on mobile. |
| **Pagination** | prev/next + page numbers with ellipsis, current has `aria-current="page"`; consider "Load more". |
| **Stepper** | numbered steps with state (done/current/upcoming), current labelled, done steps may be links back. |
| **Outline / table of contents** | sticky list, current section highlighted via scroll spy. |
| **App shell** | top bar + side nav + main + optional right panel; skip link; main scrolls, shell stays. |

## Overlays

| Component | Rules |
|---|---|
| **Dialog (modal)** | native `<dialog>`; title, body, footer actions (primary right, safe action focused for destructive); backdrop dim 40-60%; Esc closes; focus returns to trigger; max-width 32-40rem; scrolls inside body. |
| **Drawer / sheet** | edge-anchored panel; modal like dialog or non-modal for inspectors; bottom sheet on mobile with drag handle and snap points. |
| **Popover** | anchored panel, `popover` attribute, light dismiss, arrow optional, flips to stay in viewport. |
| **Command palette** | modal with search input, grouped results, shortcuts, recent items, Cmd/Ctrl+K; arrows + Enter; Esc closes. |
| **Lightbox** | media viewer, prev/next, caption, close, Esc, preload neighbors, focus trap, zoom optional. |

## Tables and lists

| Component | Rules |
|---|---|
| **Table** | sticky header, right-aligned numerals (tabular), row hover, sortable headers with `aria-sort`, selection column, row actions at right, density toggle, responsive reflow or scroll with affordance. |
| **Table selection toolbar** | appears when rows selected, shows count + bulk actions, replaces header or docks above; Esc or clear button deselects. |
| **List / metadata list** | consistent row height, leading media, title + secondary line, trailing meta/action; `dl` for label/value pairs. |
| **Tree list** | `role="tree"`, chevrons, indentation 16-20px, arrows expand/collapse, type-ahead. |
| **Overflow list** | shows what fits plus "+N more" menu; recalculates on resize. |

## Chat and AI components

| Component | Rules |
|---|---|
| **Chat layout** | scrolling message list, composer pinned bottom, safe-area aware, scroll-to-latest button when not at bottom. |
| **Message** | role distinction by alignment + surface (not color alone), avatar optional, markdown rendering, copy/regenerate/feedback actions on hover and focus. |
| **System / tool-call message** | muted, compact, collapsible details, status (running, done, failed) with icon and text. |
| **Composer** | auto-growing textarea, Enter sends and Shift+Enter newline (state it), send disabled when empty, Stop while streaming, attach, slash-command menu. |

## Layout primitives

- **Stack** (vertical gap), **Cluster/row** (horizontal wrap with gap), **Grid** (auto-fit minmax), **Section** (vertical rhythm), **Divider** (1px, decorative `role="separator"` only when meaningful), **Aspect ratio**, **Scrollable area** (visible scrollbar, keyboard focusable if scrolls), **Resize handle** (keyboard operable with arrows), **Form layout** (single column default, two columns only for short related pairs), **Visually hidden** utility for screen-reader-only text.


---

<!-- Part: cards-and-loading (references/cards-and-loading.md) -->

# Cards, and loading states

## 1. Cards

A card is **everything about one thing, grouped together**, that still makes sense on another page. A box alone does not make something a card, and a box can make a messy layout look organized without fixing it.

Rules:
1. **Fix the layout first.** If a card needs its box to hold together, the layout is wrong. Many strong cards have no box at all (a thumbnail with its own edge plus well-packed text).
2. **Isolation test.** Paste the chunk on another page. If it still makes sense, it is a card. A menu or a popover is not.
3. **Strongest card for the most interactive element.** The form or primary tool gets the lighter shade and shadow; supporting info gets a thin border or none.
4. **Pick radius and padding together.** Padding at least as large as the radius, or content pokes out of corners. Bigger cards do not need bigger corners; radius is a brand choice (sharper = serious, rounder = friendly).
5. **Nested radius**: inner radius = outer radius - padding when the gap is small; when padding exceeds the radius the formula goes negative, so use `max()`:
```css
.card { --r: 16px; --pad: 12px; border-radius: var(--r); padding: var(--pad); }
.card .inner { border-radius: max(4px, calc(var(--r) - var(--pad))); }
```
   For larger gaps, pick 8 or 12 by eye. Optional: `corner-shape: squircle` where supported for smoother Apple-style corners.
6. **Optically equal padding.** Line-height adds invisible space above and below text, so the top looks larger. Trim it: `text-box: trim-both cap alphabetic;` (progressive enhancement).
7. **Answer the worry beside the button.** Right before a click users ask "will I be charged now? hidden fees?" Put one line under the button: "Cancel anytime", "No card needed", "Free for 14 days".
8. **Sticky action for long pages**: a booking, checkout or sign-up card follows the scroll (`position: sticky; top: var(--space-4)`).
9. **Minimal cards for browse lists.** For each field ask: would users still click without it? Delete the ones that say no. Detail belongs on the next page.
10. **Always a placeholder** for a missing or loading image (fixed `aspect-ratio`), and tell the truth for missing data ("New", not "0 reviews").
11. **Icons on media** need a dark fill with white edge (or reverse) or a circle behind them so they work on the brightest and darkest images.
12. **Whole card clickable, nested controls allowed**: one stretched link (`a::after { inset: 0 }`) and secondary buttons positioned above it with `position: relative; z-index: 1`. Never put a button inside a link.
13. **Grid gaps**: space between cards about double the space inside a card's groups, so groups read as groups.
14. **Dashboard stat cards**: emphasize the one number users care about, add context (delta, period), neat column alignment for numbers, a thin progress line, subtle depth.
15. **Pricing cards**: filled button plus colored border plus lighter surface marks the recommended plan; align buttons and feature lists across cards with `subgrid` (`grid-row: span N; grid-template-rows: subgrid`) or `margin-top: auto` when the button is last.
16. **Hierarchy through size**: when all cards are equal, nothing leads. Make one bigger ("read me first"); let large cards change layout with `container-type: inline-size` and container queries.
17. **Cards vs rows**: *picking with your eyes* (photos, covers, products) -> cards. *Comparing numbers or reading names* (flights, invoices, search results, tables) -> rows. Many products use both (grid to browse, rows to search). Ask what the user is doing right now.

## 2. Loading states: pick the right loader

Perceived speed is part of UX. Show the right amount of feedback for how long the wait is and how much you know.

| Wait | Show | Notes |
|---|---|---|
| under 100 ms | nothing | instant feels instant; flashing a loader makes it feel slower |
| 100-300 ms | pressed/busy state on the control only | no page-level loader |
| 300 ms-3 s | **spinner** inline (button, small region) or **skeleton** for content | delay showing by about 150 ms, then keep visible at least 400 ms to avoid flicker |
| 1-10 s, content shape known | **skeleton** matching the real layout | lists, cards, tables, profiles, feeds, dashboards |
| known length or steps | **determinate progress** bar with % or "step 2 of 4" | uploads, exports, imports, wizards |
| over 10 s | progress with estimate, **cancel**, and "we will notify you" or continue in background | jobs, reports, AI generations |
| AI/streaming | stream tokens, or a generation shimmer with status text | show what is happening ("Reading file...", "Drafting...") |
| route/page change | thin **top progress bar** | keep old page visible until the next is ready, then transition |
| images/video | fixed `aspect-ratio` placeholder (solid color or blur-up) | no layout shift; lazy-load below the fold |
| infinite list | skeleton rows at the bottom, plus a "Load more" fallback | never block the footer |
| refresh | pull-to-refresh spinner on mobile; keep stale data visible while revalidating | stale-while-revalidate |
| offline/slow | queue and show sync state ("Saving... / Saved / Offline, will sync") | never silently drop work |

### Skeleton rules
- Same shape, size and position as the real content so nothing shifts when data arrives (reserve height).
- Subtle low-contrast shimmer or pulse; one direction (left to right), 1.2-1.6 s; **static** under `prefers-reduced-motion`.
- Only for content with a known layout; do not skeleton the unknown or very fast content.
- Mark the region `aria-busy="true"` and give one visible or screen-reader "Loading" status; swap with a short fade, not a jump.
- Show real chrome immediately (nav, titles, filters, buttons); only the data area is skeleton.
- Time-limit: after about 10 s show a retry or error state instead of an endless skeleton.

### Spinner rules
- Small, centered in its container, inline in buttons (keep the button width fixed; `aria-busy="true"` and disable repeat clicks), 16-20 px inline, 32-48 px for a region.
- Use for short, indeterminate waits; never a full-page spinner for content you could skeletonize.
- `role="status"` with a text alternative ("Loading invoices"); do not rely on the animation alone.

### Progress rules
- Determinate when you know it; indeterminate only when you do not. Never fake progress that jumps to 99% and stalls.
- Show what is happening and what comes next; allow cancel for long tasks; confirm completion with a clear success state and next step.

### Optimistic UI
For reversible, likely-to-succeed actions (like, check off, rename, reorder) update immediately, send in the background, and roll back with a clear message and a retry if it fails.

### States around loading
Loading -> **loaded**, **empty** (explain and give the next action), **partial**, **error** (what happened, why, retry, input preserved), **timeout**, **offline**, **stale**. Design all of them with the loader.

### Brand and motion
Loaders are part of the brand's body language (see `motion.md`): same easing and duration tokens, one loader style per product, no gimmicks, always under reduced motion a calm static alternative.

### Quick CSS (see `assets/components.css`)
`.spinner`, `.dots`, `.skeleton` (+ `.skeleton-text`, `.skeleton-avatar`, `.skeleton-block`), `.progress` (determinate and indeterminate), `.progress-top`, `[aria-busy="true"]` on buttons and regions, and `.shimmer-text` for AI "thinking" status.


---

<!-- Part: icons-and-type (references/icons-and-type.md) -->

# Icons, symbols and type

Icons are symbolic communication: a shared visual cue that expresses an action or meaning faster than words. Type carries tone before anyone reads a word. Both must be consistent, clean and accessible.

## 1. Icon system

**Default set: Material Symbols** (Google Fonts, free, open, one family with weight/fill/grade/optical-size axes). Any single consistent set is fine if the project already has one (obey the project). Never mix sets, stroke weights or fills; never use emoji as icons.

Loading options (pick one, in this order of preference):
1. **Inline SVG** of only the icons used (best performance, no font dependency; copy path data from the set).
2. **Self-hosted subset** variable font with only needed glyphs (`icon_names=` subsetting on Google Fonts, or a local subset).
3. **Stylesheet link** (fast to start, heavier): `https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,300..500,0..1,0` with `font-display: block` risk handled by hiding until loaded.

Use rules:
- One style (Outlined, Rounded or Sharp) and one weight for the whole product; filled icons only for the active/selected state.
- Size matches the text line: 20px beside 14-16px text, 24px standalone, 16-18px inside dense tables. Optically align to the text baseline (`vertical-align: -0.125em` or flex centering).
- Color inherits text (`currentColor`); semantic color only for status, always with text.
- Decorative icon next to text: `aria-hidden="true"`. Icon-only control: accessible name (`aria-label`) plus tooltip, and a target of at least 44px (24px minimum).
- Icon + label together when meaning is not universal. Icon-only only for the universal set below.
- Never rely on an icon alone for destructive or financial actions.

### Where the usual icons go (use these conventions)

| Place | Icon (Material Symbols name) | Notes |
|---|---|---|
| Search field, leading | `search` | clear button `close` trailing when filled |
| Code/command/snippet block, top-right | `content_copy` -> `check` on success | auto-add (section 3) |
| Copyable value (API key, URL, ID) | `content_copy` | trailing inside the field |
| Password field, trailing toggle | `visibility` / `visibility_off` | label changes with state |
| Navigation menu (mobile) | `menu` | bottom/thumb zone when primary |
| Close / dismiss (dialog, toast, chip) | `close` | top-right, named "Close" |
| Back | `arrow_back` | top-left; chevron on iOS-style |
| Forward / next / "learn more" | `arrow_forward` | trailing the label |
| Dropdown / expand | `expand_more` / `expand_less` | rotates, with `aria-expanded` |
| Overflow menu | `more_horiz` (row) / `more_vert` (card) | named "More actions" |
| Add / create | `add` | label "New ..." beside it |
| Edit | `edit` | |
| Delete | `delete` | danger color, confirm or undo |
| Download / upload / share | `download` / `upload` / `share` | |
| External link | `open_in_new` | trailing, with "opens in new tab" in the name |
| Settings | `settings` | |
| Profile / account | `account_circle` / `person` | |
| Notifications | `notifications` | unread dot, not number only |
| Help | `help` | tooltip + link to docs |
| Info / success / warning / error | `info` / `check_circle` / `warning` / `error` | banners, toasts, field errors |
| Filter / sort | `filter_list` / `sort` | |
| Home / dashboard | `home` / `dashboard` | nav |
| Calendar / time | `calendar_today` / `schedule` | date pickers |
| Loading | spinner element, not an icon glyph | `aria-busy` |
| Theme toggle | `light_mode` / `dark_mode` | |
| Language | `language` | switcher |
| Mail / phone / location | `mail` / `call` / `location_on` | contact blocks |
| Star / favorite | `star` / `favorite` | filled when on |
| Drag handle | `drag_indicator` | with keyboard alternative |
| Copied feedback | `check` for 1.5-2 s, announce "Copied" | polite live region |

Place leading icons in inputs and list rows, trailing icons for actions and chevrons. Keep a consistent icon column so labels align.

## 2. Symbolic meaning (use the shared language)

- A symbol works when the audience already knows it (magnifier = search, arrow = continue, play triangle = media). Prefer the obvious; invent only for a brand mark.
- Shape psychology also applies to UI: circles friendly and inclusive, squares and rectangles stable and trustworthy, triangles directional and energetic, hexagons connected and technical, organic curves natural and calm, angular shapes sharp and strong. Rounded corners soften and make a product feel approachable; sharp corners feel formal. Match shape language to the brand's emotion and keep corner radius consistent.
- Symbols and gestures change meaning across cultures (thumbs-up, owls, check and cross); check the audience.

## 3. Copy buttons and other automatic helpers

Anything the user is meant to copy gets a one-click copy control automatically:
- Code blocks, terminal commands, install lines, API keys, URLs, IDs, webhook secrets, invite links, share links, error codes for support.
- Button top-right inside the block, always visible on touch, visible on hover/focus on desktop, 32-44px target.
- On success: swap the icon to `check`, change the label to "Copied" for about 1.5 seconds, announce through a polite live region, and fall back to selecting the text if the clipboard API fails.
- Multi-line command blocks copy without prompt characters (`$`) and without line numbers.
- Include `assets/enhance.js` (progressive enhancement, no dependencies): it adds the button to every `pre` block and every `[data-copy]` element automatically.
- Related automatic helpers: "show/hide" on secrets, "regenerate" with confirmation, `autocomplete` and `inputmode` on fields, paste-friendly OTP inputs, a clear (`close`) button on search, a character counter near limits, and a "Back to top" only on very long pages.

## 4. Fonts: good, clean, readable

Rules:
- **One family is usually enough; two at most** (e.g. clean sans for UI, plus a serif or mono for a distinct job). Build hierarchy with size, weight and color, not more families.
- Prefer **variable fonts** (one file, many weights), `font-display: swap`, subset to the scripts you serve, preload the one or two critical files, and set a metric-matched fallback to avoid layout shift.
- Body 16px minimum, line-height 1.5 (Indic and other tall scripts 1.6-1.8), line length 60-80 characters, no negative letter-spacing on small text or connected scripts, slight negative (-1% to -3%) only on large Latin headings.
- Numbers in tables, prices and metrics: `font-variant-numeric: tabular-nums`.
- Sentence case beats ALL CAPS for readability; use caps with +4-8% tracking only for tiny labels.
- Avoid thin weights (<300) and decorative display fonts for body; avoid more than 3 weights in use.

Clean, well-supported choices (open licenses; verify license for your use):

| Role | Good options | Feel |
|---|---|---|
| UI sans, neutral | Inter, Geist, Source Sans 3, IBM Plex Sans, Noto Sans | clean, product, readable |
| UI sans, friendlier | DM Sans, Plus Jakarta Sans, Manrope, Nunito Sans, Figtree | warm, modern |
| Geometric / futuristic | Outfit, Sora, Space Grotesk, Lexend | tech, bold |
| Serif for personality | Source Serif 4, Newsreader, Fraunces, Lora, Merriweather | editorial, trust, premium |
| Monospace for code | JetBrains Mono, IBM Plex Mono, Geist Mono, Fira Code | commands, IDs, keys |
| Indic scripts | Noto Sans Devanagari / Bengali / Tamil / Telugu etc., Hind, Mukta | pair with a Latin sans of similar x-height |
| Arabic / Hebrew | Noto Sans Arabic, IBM Plex Sans Arabic, Heebo | RTL tested |
| CJK | Noto Sans CJK, system CJK fonts | do not ship full CJK web fonts to slow networks |

System stack fallback (zero download, fast and clean):
```css
font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif;
font-family: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
```

Choose type from the brand's emotion (symbolic meaning): a modern clean sans for technology and speed, a serif for heritage and trust, a rounded sans for friendly consumer products, a mono accent for developer tools. A playful face on a serious product, or the reverse, sends the wrong message.

Define roles once as tokens: `--font-ui`, `--font-display`, `--font-mono`, and a type scale (`--text-xs` to `--text-4xl`).


---

<!-- Part: identity-and-anti-slop (references/identity-and-anti-slop.md) -->

# Identity, point of view, and escaping "AI slop"

Models and templates converge on the statistical average: the same safe font, the same gradient, the same card grid. Users spot it in seconds and read it as "no one thought about this". Your job is to bring a point of view.

## 1. Why everything looks the same

- Models reproduce the most common patterns they have seen. With no direction they output the average of every site: a purple/indigo gradient, a safe sans font, centered text, rounded cards, a generic tagline.
- Popular kits and templates ship defaults (a default brand color, default radius, default components). Many people never change them, so defaults multiply.
- Teams copy what successful products look like without knowing why it worked (copy of a copy). The look spreads; the reasoning does not.
- Avoiding one cliche just moves to the next safe choice (replace one default font with another). Fix it with a stated direction, not a ban list.
- Copying is fine for a weekend project. For a product people depend on, design for someone in particular.

## 2. Tells of a generic, machine-made UI

Check for these and remove or justify each:
- Small "eyebrow" text above every headline, purely decorative.
- Gradient-filled headline text with no relation to the brand; purple/indigo/pink gradients by default.
- Monospace type used as decoration (tags, footers, labels) with no reason.
- A row of pill badges listing selling points; too many badges and action chips.
- Emoji used as icons; mismatched or default stock icons.
- A generic mascot or abstract blob with no brand story.
- The same two-column section layout repeated six times; identical cards in a 3-up grid; stat-card soup.
- One mood top to bottom (all dark green, all white) with no atmosphere or people.
- Bottom-of-page wall of tiny links with no hierarchy; many equal-weight calls to action.
- Buzzword taglines ("Empower your tomorrow today"), vague promises, "Welcome to X".
- Everything centered, glassmorphism everywhere, heavy drop shadows, decorative blur.
- No images; no real faces or places; the interface describes the product but never shows its world.
- Components that exist because "apps have them": arrows pointing the wrong way, account menus that show what the user already knows, onboarding slideshows.
- A product that talks about its audience but is not designed like it knows them (a restaurant tool with no food, no kitchen, no menu).

### Sixty-second slop check
1. Cover the logo. Can you still tell what brand and what category this is?
2. Count decorative elements (eyebrows, gradients, pills, emoji). Each needs a job.
3. Is there one memorable, ownable element (type, color, illustration, motion, layout)?
4. Does the imagery show the real audience or product in use?
5. Does the copy name a specific person and outcome?
6. Are sections varied in rhythm, density and background?
7. Would this look wrong for any other product? If it fits any product, it fits none.

## 3. Form a point of view first

Answer in writing before generating anything:
- Who is it for (specifically), and what feeling should they have in the first second?
- Why would they open it and how will they use it?
- What will they want next, and what are we deliberately leaving out?
- Name three adjectives for the brand and three things it is *not*.
- What is the one thing a person will remember? (a color, a character, a layout idea, a motion, a voice)

If no opinion is given, make one and state it. A defensible choice beats the average.

## 4. Build an identity (not a mood board)

1. **Imagery first**: choose or generate a few images with the right atmosphere (moody, warm, clinical, playful) with real people, places or objects from the audience's world.
2. **Palette from the images**: pull earthy or relevant tones; add one or two accents; define semantic colors separately. 60/30/10 split (dominant, secondary, accent).
3. **Type with intent**: a clean workhorse sans for UI; add a serif or a distinctive display face only where personality is needed (a printed-menu feel, an editorial voice). Pair for contrast in structure, not in noise.
4. **Icons**: one consistent set whose stroke and corner style match the brand; draw feature icons in accent colors; never emoji.
5. **Texture**: noise, grain, paper, grid, or none; one decision, applied consistently.
6. **Shape language**: corner radius, border weights and shadow style that match feeling (round + soft = friendly; tighter + crisp = professional).
7. **Logo mark and voice**: simple mark, tone of voice samples (headline, error, empty state).
8. Record everything in a design language file (`DESIGN.md`) and make every later screen read it first.

None of this comes from a formula. It comes from what conveys the right feeling for the audience. Because layout and identity are separable, the same wireframe can carry radically different identities.

## 5. Coherence: recognizable without the logo

Strong brands are identifiable by layout, components, motion and emotion, not only logo or color. Different products can share colors yet differ in structure and rhythm. Make your component shapes, spacing, type, illustration and motion work as one family: related, not identical (same team, different jersey numbers). Let the user customize one thing (theme, card design) when it deepens ownership.

## 6. Fewer decisions, better

- An expensive look comes from restraint: one typeface (or one plus a single tasteful accent face), a nearly monochrome palette plus one accent, generous space, a strict grid.
- Ask of every element "what can I cut?" If it serves no direct purpose, remove it. Function and form follow the same rule.
- Constraints force better solutions; work inside a small set of sizes, colors and components.
- Time-tested solutions beat trends; do not follow a trend unless it serves this audience.

## 7. Functional (grid-first) principles

- **Cut** everything that does not pull its weight (cognitive load, Hick's law).
- **Grid** imposes order: columns, margins and baseline give predictability and make responsive layouts and new sections easy. Information can be grouped without lines.
- **Typography is communication**: familiar clean sans-serif faces process fastest; hierarchy through size and weight; ragged-right left-aligned body.
- **Navigation without digging**: include only what is necessary; if there are few pages, show them (no hamburger on desktop); put the thing most visitors came for at the front (a menu on a restaurant site).
- **Efficiency**: get to the point fast; fewer options, faster decisions.
- **Scalability**: modular systems grow without breaking; clean design makes clean code.
- **Accessibility from the start**: simple, logical and legible design helps everyone.

## 8. Turn taste into rules AI can follow

- A design system is the way to make taste repeatable: logo, type scale, color tokens, buttons, icons, imagery/illustration style, spacing, radii, motion, voice.
- To revamp an existing site: capture it (screenshot or DOM/CSS snapshot), extract tokens and components into a design file, then generate new pages that read that file.
- Starting fresh: study a few reference systems for structure, but do not copy; choose type pairings and an icon pack deliberately.
- Write the rules once in `DESIGN.md` and instruct the agent to read it before every UI task.
- Bad generated screens are usually missing context; supply audience, reference screens and the design file rather than rewriting the prompt.

## 9. Design the unglamorous parts

Premium products design what generic ones skip: empty states, errors, loading, success, blocked and offline states, tooltips, keyboard focus, long/short/missing content, notifications, and the copy in each. Copy sounds like a person who knows the user.

## 10. Context-aware over copied components

Copy the reason, not the result. Before adding a popover, menu, modal or onboarding, answer: "What does the user expect to happen when they open this, and what do they need?" Then choose contents and styling from the product and audience, not from what other apps put there.


---

<!-- Part: composition-and-color (references/composition-and-color.md) -->

# Composition, hierarchy and color

Design principles decide what the eye should do; composition decides where things go; color carries emotion and meaning.

## 1. Principles (each one guides the eye)

- **Contrast** makes two things distinguishable: size, weight, color, brightness, shape, space. Brightness difference is caught fastest; two colors of equal brightness read as the same. Use contrast to make the important thing stand out and to keep text readable. One different thing among many similar things gets all the attention.
- **Negative space is part of the design.** Empty space gives focus and premium feel; crowding every corner signals discount. Isolate something by surrounding it with space rather than enlarging it. Decide space; do not leave it over.
- **Repetition, pattern, rhythm.** Repeating the same type, radius, color and spacing creates consistency; repeated enough, it becomes texture (pattern); repetition with controlled variation (same shape, changing size or gaps) creates rhythm and flow. Do not break rhythm randomly.
- **Unity and harmony.** Elements should be related, not identical: shared palette and style with variation. Everything identical is robotic; everything different is scattered. Unity matters most when assembling parts from different sources. Break the system only with intention and keep the break consistent.
- **Balance and tension.** Every element has visual weight (bigger, brighter, bolder, denser = heavier). Symmetric balance conveys authority and trust (government, bank, corporate). Asymmetric balance and tension convey energy (games, sports, launch pages). Pick by purpose.
- **Hierarchy** decides the order of attention: first, second, last. If everything is emphasized, nothing is. Build it using the other principles. A news ticker with five competing moving boxes has no hierarchy.

## 2. Composition tools

- **Rule of thirds**: divide the frame into a 3x3 grid and place key items on the lines or intersections; offset the subject and give the other side room (text on one third, subject on the other). A starting point, not a law; centering is valid for symmetric, formal or statement layouts.
- **Leading lines**: roads, edges, shadows, arrows, gaze direction guide the eye. Animated lines turn static direction into motion. Do not turn every line into an arrow.
- **Frame within a frame**: a window, mask, card or device bezel isolates the subject and contains attention. Use sparingly; the viewer should feel the message, not the technique.
- **Grid**: an invisible structure for alignment, widths and gaps. Use for many elements, consistency across sections or frames, and responsive adaptation. Grids give structure; once understood they can be broken.
- **Purpose test**: every element needs a reason for its position. If you cannot say why it is there, move or remove it.
- **Poster test**: each panel or screen section should be good enough to print as a poster; judge each viewport as a composition.
- **Portrait crops**: full-length portraits suit narrow, tall mobile frames; deliberately crop for mobile instead of shrinking the desktop image.
- **Layering**: back elements larger, front smaller, always a safety margin around text; vignette edges to pull attention to the center.

## 3. Color theory for UI

- **Color wheel**: primaries, secondaries, tertiaries; relationships (opposites, neighbors) decide harmony.
- **Temperature**: warm (red, orange, yellow) = energy, urgency, appetite, attention; cool (blue, green, purple) = calm, trust, stability, professionalism.
- **Hue, saturation, brightness**: hue = which color; saturation = intensity (high = loud and energetic, low = muted, soft, premium); brightness = light/dark. The same blue feels corporate or playful depending on saturation and tone.
- **Psychology (context-dependent, not fixed)**: red = urgency, passion, danger; blue = trust, security; yellow = optimism, attention (overuse is childish or irritating); green = growth, health, money, nature; black = luxury, power; white = clean, minimal; purple = creativity, luxury, imagination; orange = friendly, energetic, affordable (good for CTAs). Culture, audience, industry and context change meaning; check the target audience.
- **Harmonies**:
  - Monochromatic: one hue in several tints/shades: simple, professional, safe for minimal and luxury.
  - Analogous: neighbors on the wheel: soft, natural, pleasing.
  - Complementary: opposites: strong contrast, pop. Use one as dominant and the other for action (blue background, orange button); equal amounts feel aggressive.
  - Split-complementary: base + the two neighbors of its opposite: bold but gentler.
  - Triadic: three evenly spaced: vibrant, playful; control with one main, one supporting, one accent.
  - Neutrals (black, white, grey, beige, cream): balance and premium feel; a design does not need bright color.
- **60/30/10 rule**: 60% dominant (background or brand feel), 30% secondary (support), 10% accent (CTA, key text). Example: deep blue 60, white 30, orange 10.
- **Count**: usually 2-3 main colors; more makes it messy.
- **Contrast and readability first**: text must read; check foreground against background; light text on light background fails; important elements must separate from the background.
- **Test in grayscale**: if hierarchy still works without color, color will work better.
- **Process**: 1 purpose -> 2 audience -> 3 brand personality -> 4 target emotion -> 5 dominant color then secondary and accent -> 6 contrast check -> 7 grayscale check.
- **Common mistakes**: too many colors; random choice; poor contrast; trend-chasing against brand (neon gradients on a serious corporate brand); ignoring brand personality (premium, playful, health-related).
- **Cultural meaning**: the same color means different things by region and occasion (white as purity and mourning; bright colors at festivals or at funerals). Check before shipping to a new market.

## 4. Applying it in a UI

| Decision | Rule |
|---|---|
| Primary action | the one accent-colored, highest-contrast filled element in the viewport |
| Secondary actions | outline or ghost, neutral |
| Success / warning / error | semantic colors with icon and text, not color alone |
| Backgrounds | neutral or tinted brand color; text contrast verified for both themes |
| Dark mode | same hues, adjusted lightness; lighter surfaces for elevation; lower border contrast |
| Charts | colorblind-safe categorical set, up to about 6 series; color encodes meaning |
| Imagery | color-graded to the palette; text area calm or scrimmed |

## 5. Movement and flow (guide the eye in levels)

1. **Direct guidance**: arrows, gaze, lines, a bridge element pointing to the CTA. Obvious and fine for simple pieces.
2. **Hierarchy flow**: larger and bolder first, then medium, then small; size and contrast create an invisible path with no arrows.
3. **Layered flows**: a main route plus small side loops (extra detail) that return to the main path; more time on the page, but keep secondary paths weaker than the primary.
4. **Implied motion**: repetition, progressive scaling, blur, tapered patterns and diagonals make still layouts feel alive.
5. **Flow disruption**: one deliberate interruption (a rotated block, an off-grid element) forces re-engagement; intentional, never random.
6. **Temporal flow (rhythm)**: sequence impact, linger, release: a fast hero, slower detail, then empty space. Plan how long the eye lingers per section on pages too.

Where the eye ends is where the action goes: the CTA sits at the natural end of the scan path (often bottom-right of a block in left-to-right cultures).

## 6. Grids

- A grid decides hierarchy: span more columns for what matters. Align most things to it, then break it with one deliberate element for contrast.
- Types: column (web default, 4/8/12), modular (product cards, dashboards; vary module size to promote featured items), baseline (type aligned to a rhythm unit, e.g. 4 or 8 px), manuscript (single column for reading), hierarchical, asymmetric (hero takes more space), square (galleries), compound (columns plus modules), rule of thirds for placement.
- Sub-divide for detail (a 12-col grid that supports 2, 3, 4, 6 splits). Grids create white space on purpose: decide which cells stay empty.
- Keep line length 60-80 characters through column width, not by accident.
- Golden ratio (about 1:1.618) is a starting proportion, not a law.

## 7. Leverage point, rhythm, friction, transferability

- **Leverage point**: the one thing that must be seen first. Make it dominant with scale, contrast, position and isolation; push everything that competes with it back.
- **Internal rhythm**: consistent margins, gutters and alignment build trust; one well-placed disruption re-engages attention. Fast rhythm for skimmable content, slower for dense content.
- **Friction and flow**: tight spacing, overlap or odd cuts can add energy in small doses ("seasoning"); keep flow zones clear so reading never breaks. Bad friction hides the message.
- **Transferability**: the design must hold when shrunk, on light and dark backgrounds, and across mobile, print and motion. Test at thumbnail size.

## 8. Pattern, texture and sensory cues

- Pattern is repeated elements creating a consistent theme; it should enhance the design, not become it. Overuse feels clunky and hides the message. Use it for unity (shared texture across type and illustration), not decoration.
- Texture communicates quality and character (wood = natural and warm, linen or emboss = premium, grain = human and crafted). Repeat one or two sensory cues (grain, gradient, light direction, rhythm) across the product as a recognition loop.
- Nostalgia: pair familiar period cues (color tone, texture, type) with modern rhythm.
- Emotional clarity: one emotion per design (calm, defiance, joy, power); anchor color, shape, type and space to it; a stranger should feel it in under a second. Sitting in the middle is forgettable.

## 9. Psychology techniques for layouts (use ethically)

- Cleaner, simpler layouts first (Gestalt: proximity, similarity, continuity, figure-ground); remove clutter before adding technique.
- Emphasis: make one phrase bold or accented; use urgency or "do not miss" language only when true and never to deceive.
- Reserve one accent color for the key element (the "red dot" principle); too many urgent elements cancel each other. Notification dots work through color salience and variable reward; use sparingly and never to manufacture compulsion.
- Show the desire first, then the offer (bait then information) when the scan path is top to bottom.
- Hand-drawn and illustrated elements signal authenticity and warmth; use them where "handmade" is the promise.
- Type that speaks the audience's language: modern clean sans for fast, trendy audiences; serif for heritage; avoid playful faces on serious or fast niches.
- Color theory works at the level of the majority, not everyone: warm yellow and orange read as happy; complementary contrast makes the product stand out; bright high-contrast palettes lift click-through in feeds. Test with real audiences (A/B) rather than assuming.
- Hidden or subliminal tricks are fine only when harmless and clever (a hidden shape that rewards a second look); never manipulate below awareness against the user's interest.


---

<!-- Part: visual-system (references/visual-system.md) -->

# Visual system: concrete rules and values

Defaults for when the project has no system. If a design system exists, it wins.

## Affordances and signifiers

- UI should show what it does without instructions. Use containers, selected states, grayed-out inactive states, hover and press states, active nav highlights, tooltips.
- Containers group; fill or border marks selected; reduced contrast marks inactive; cursor and hover mark clickable.

## Visual hierarchy

Three tools: **size, position, color/contrast.** Hierarchy is created by contrast between things (big vs small, colorful vs neutral).

Card example (travel, ride, product):
- Image first: adds color and makes scanning fast.
- Most important text (item name) large, bold, top.
- Secondary details (time, date, location) smaller and below.
- Price: right-aligned, distinct color so it pops.
- Replace "from / to" labels with icons plus a connecting line when the meaning is clear.
- Top-to-bottom: most important near the top.

Another hierarchy technique: same font size, different opacity (for example 100% vs 55%) so secondary text recedes without adding a new size.

## Spacing and layout

- 4-pt (or 8-pt) system. Everything is a multiple because you can halve it cleanly; consistency matters more than the number.
- Grids are guidelines. Highly structured repeating pages (galleries, blogs, product grids) benefit from columns: 12 desktop, 8 tablet, 4 mobile. Custom landing pages may break the grid.
- White space beats extra ornament. Typical section: large heading, subtext, buttons with about 32px between items; group announcement + heading, heading + subtext tighter.
- Place buttons at least about twice the distance from the subtext as heading-to-subtext, because large headings already contain internal vertical air.
- Keep a safety margin of empty space around text that sits on or near imagery.
- Layout choice follows content's job:
  - Profound statement: centered, large type, lots of space.
  - Feature list supporting visuals: bento grid so nothing is lost off-screen.
  - Steps: sequential layout with large visuals (less "step-like" boxes, bigger images).
  - Hero variants: text left + image right; text top + image below; full-bleed image; image carousel; text below image (rare).
  - Text alignment variants: centered (most common), left, or body+CTA pushed right.

## Typography

- Usually one typeface is enough. Pick a clean sans-serif and commit; add a serif only when personality calls for it (for example a printed-menu feel for restaurants). Avoid mono unless it fits.
- Large text trick: letter-spacing about -2% to -3% and line-height about 110-120% makes headings look professional.
- Body: line-height about 1.5, unitless. Max line length about 60-80 characters.
- Landing pages: no more than about 6 sizes. Dashboards: compact range, rarely above 24px.
- Sizes in `rem`, never fixed pixel heights on text containers.
- Fluid headings: `clamp(2rem, 1rem + 5vw, 4rem)`.
- Balance headlines (`text-wrap: balance`), prettify paragraphs (`text-wrap: pretty`).
- Hero copy: aim for a short headline (about 7 words) and short subtext (about 14 words). One actionable promise of what the product does.

## Color

- Start with **one primary color** (brand). Lighten it for backgrounds and tints, darken it for text and pressed states. This is half a color ramp already.
- Build a ramp (for example 50-900 steps) for chips, states, charts and borders.
- **Semantic colors** carry meaning: blue = trust/info, red = danger/urgency/error, yellow = warning, green = success. Use color for purpose, not decoration, and always pair with an icon or text.
- Derive palette from your imagery (earthy tones from moody photos) and pick accents from a reference palette site.
- Moody/premium directions: dark image, noise overlay, earthy neutrals; friendly directions: warm backgrounds, saturated colorful visuals, large rounded corners.
- Contrast minimums: 4.5:1 body, 3:1 large text/icons/UI boundaries.
- Do not communicate state with color alone.

## Dark mode

- Declare support: `<meta name="color-scheme" content="light dark">` and `:root { color-scheme: light dark; }`.
- Define paired tokens with `light-dark()`.
- Lower border contrast (light borders look harsh on dark).
- Depth comes from lighter surfaces layered on darker backgrounds, not shadows.
- Dim saturation and brightness of chips and badges; flip their text treatment for hierarchy.
- You are not limited to navy and gray: deep purples, reds, greens, warm blacks work.
- Use `accent-color`, `scrollbar-color`, and `::selection` to align native UI with the theme.

## Shadows and depth

- Most default shadows are too strong. Reduce opacity, increase blur.
- Cards need less than popovers and menus, which sit above other content and need stronger shadows.
- Inner + outer shadow combos make tactile raised buttons. Rule: if the shadow is the first thing you notice, dial it back.

## Icons and buttons

- Icons are usually too large. Match icon size to the font line-height (for example 24px icon with 24px line-height) and tighten the label.
- One icon set, one stroke weight.
- Ghost button = a button with no background until hover (typical sidebar links). Primary + secondary CTA side by side: filled primary, ghost or outline secondary.
- Button horizontal padding about double vertical. Large primary CTA, bubbly/rounded for friendly, tighter radius for professional.
- Every button needs at least: default, hover, active/pressed, disabled; add loading (spinner) when async.

## Inputs and feedback

- Inputs: default, hover, focus, filled, disabled, error (red border + message + icon), warning (optional), success.
- Whenever the user does anything, show a response: spinner while loading, success message on completion, micro-animation on scroll or swipe.
- Escape hatches: a link to login on sign-up, a way back or cancel in every flow.

## Micro-interactions

- A micro-interaction is feedback that confirms an action beyond a state change: a "Copied" chip sliding up after clicking copy, a heart that pops on like, a checkmark that draws on completion.
- Range from practical (confirmation) to playful (delight). Keep brand-consistent and short.

## Imagery and overlays

- High-quality imagery makes or breaks a landing page; busy backgrounds break legibility.
- Keep the focal point of an image unobstructed by text; place text above, below or beside it.
- Text over images: a full-screen dark overlay flattens the image; prefer a **linear gradient** that reveals the image and fades to a readable background behind the text; optionally add progressive blur over the gradient.
- Add subtle noise to dark or image backgrounds for texture and to help text contrast.
- Darken edges (vignette) to pull attention to the center.
- Scattered-looking composition is controlled: larger elements behind, smaller on top, always a safe margin around text.

## Content robustness

- Truncate long names (`text-overflow` / line-clamp) and give them a tooltip or detail view.
- Put a circle or scrim behind overlay icons (save, favorite) so they stay visible on bright images.
- Reserve image space (width/height or aspect-ratio) to avoid layout shift.
- Design each list for 0, 1, many and very long.

## Motion values

- Micro (hover, press): 100-200 ms. Component transitions (menus, tabs): 200-300 ms. Large moves (page, sheet): 300-500 ms.
- Ease-out when entering, ease-in when leaving, spring or custom easing for physical feel; settle motion like real objects.
- Repeat a small set of motion patterns so motion becomes part of brand identity (for example: sections slide away with slight blur as the next section covers them; gradient transitions between sections).
- Auto-rotating content: pause on hover and offer a pause control.
- Zoom slightly on image hover for interactive galleries.

## Navigation patterns

- Few links: inline top nav. Many links: consolidate into a menu that animates in with purpose.
- Mobile: bottom tab bar for primary destinations; keep platform conventions.
- Progressive disclosure: show what's needed, reveal more on demand (search bar shrinks and expands on click; "Load more" instead of infinite scroll when users need control or footer access).

## Design systems

- Match system weight to team: lean and flexible for a startup; deep and formal for many products.
- Defining rules (spacing, type scale, interaction patterns) is often more valuable than the first design: it gives an architecture for expansion.
- A system is a shared language, not sameness. Break it deliberately and document why.
- Same layout plus a different identity yields a very different feeling; keep layout and identity separable (tokens).


---

<!-- Part: product-patterns (references/product-patterns.md) -->

# Product patterns: genres, landing pages, onboarding, retention

## 1. App design genres

Every premium app picks a genre and commits. An app with no genre looks like the average of all apps (gradients, emojis, stat cards, generic white space).

| Genre | For | Rules | How to stand out |
|---|---|---|---|
| **Quiet** | productivity, planners, finance, travel tools | neutral background, one accent color, type does the work, no decoration, big numbers, small labels, lots of space | stay calm everywhere, add one signature moment people want to screenshot (a live-activity takeover, a colorful day timeline) |
| **Character** | wellness, habits, learning, companions, kids | a character with real emotions, rounded shapes, bold owned colors, big celebrations | give the character a job and a story; if you delete it the app should stop working (it grows, reacts to streaks, is the conversation) |
| **Atmosphere** | sleep, meditation, focus, mood | full-screen imagery or 3D, dark or soft colors, slow motion, very little text, sound as part of design | own one material or object everywhere (home, score, ads) |
| **Data** | fitness, health, sleep, money tracking | one hero number per screen, color means something (green good, red warning), rings and gauges instead of tables, numbers that animate | do not just show the number, say what it means in plain language ("You slept badly. Take it easy today.") |
| **Loud** | social, events, dating, creators | huge expressive type, user content as the design, themes and effects users can pick and share | let people make it theirs; the layout underneath stays strict, only the skin is loud |

Trend notes:
- Trackers evolved from dashboards to a caring-for-a-pet loop. Logging is a chore; looking after something that needs you is not.
- A growing class of apps lives where users already are: widgets, lock screen, live activities, Dynamic Island, notifications. There, you get about 2 seconds and a few centimeters: one number, one action, readable at a glance. Design the widget first, the notification second, the app last.
- Notifications are screens. Bad: "Don't forget to log today." Good: specific, well-timed, human, tied to a feeling or event.

What every premium app shares:
- one job per screen, one system, one font family, one icon set, one spacing scale
- motion that settles like real objects
- copy that sounds like a person
- designed moments AI-generated UIs skip: empty screen, error, win, blocked state ("You set this rule yesterday. Past you was right." instead of "Access denied")

## 2. Useful over pretty (app-building rules)

1. **Core first.** Build the working core before polishing screens. If people will not use the ugly version, they will not use the pretty one.
2. **Audit decoration.** For every custom illustration, transition and animation ask what it does for the user. Keep it if it helps comprehension; otherwise keep it knowingly as craft, not for users.
3. **Keep only one thing unique.** Use native components for navigation, tab bars, back buttons, settings. Spend craft on the screen that defines the product (camera screen for a camera app, trading flow for a trading app).
4. **Highlight one thing at a time.** Decide what is loudest and tone down the rest. More than two highlights on a screen means you have not decided.
5. **Trust numbers.** Pick one metric (signups, retention, flow conversion), test variants.
6. **Watch five real people.** Hand over the phone, say nothing, do not help, do not ask them to explain; watch hesitation. Fix and repeat until nobody gets stuck.
7. **Make many bad designs.** Explore 10 rough directions, narrow to 3, pick 1. Practice with one screen per day under a time limit.

## 3. Landing page and website structure

Typical high-performing flow:
1. **Hero**: one actionable headline that promises what the product does; short subtext; primary CTA (and optional secondary); strong visual that relates to the audience; proof stats.
2. **Logo ribbon / immediate proof** (rotating or static).
3. **How it works** (large visuals, not tiny step icons).
4. **Features**: tabs, bento grid or alternating rows; large images, minimal text (cut most of the copy).
5. **Social proof**: testimonials from people like the visitor, placed close to CTAs; less blocky than a wall of quotes.
6. **Pricing** (if relevant): arranged on purpose, recommended plan highlighted, honest about who each plan is for.
7. **Final CTA**: heavy bold type, image or brand background, left-aligned or centered, one action.
8. **Footer**: real navigation and legal links.

Hero checklist:
- Nav is small and quiet; most prominent item is the member/login or primary action.
- Text block does not dominate; spacing is intentional; headline short.
- Image focal point not covered; background not busy; text readable.
- Stats below use contrast via opacity rather than extra sizes.
- Above-the-fold image prioritized for load; explicit dimensions.

"Frankenstein" method for original layouts:
1. Collect sections you like from 4-6 sites (hero from one, logo ribbon from another, features from a third, testimonials from a fourth, CTA from a fifth).
2. Adjust each to the new brand: change imagery to the audience, cut text, enlarge visuals.
3. Strip it to a wireframe, discard the sources.
4. Apply your identity: background, noise, type, accents, icons, imagery.
5. The same wireframe can carry different identities, producing entirely different feelings.

Make sites feel alive, not soulless:
- Show the audience (restaurant items for restaurant software; laptops and keyboards for freelancers).
- Real images, specific language, a distinct visual identity.
- Avoid the "vibe-coded" look: no images, generic copy, monospace fonts, identical cards.

## 4. Onboarding and flows (UX example)

Typical SaaS onboarding:
1. Name + email (with escape hatch to login).
2. Verify email by link/code. Decide: block until verified, or allow continuing with a gentle reminder. Either can be right; choose deliberately.
3. Create workspace; ask team size.
4. **Branch**: team path (invite teammates) vs individual path (skip invite, solo setup).
5. Land in a useful first state with the core action visible.

Design principles for flows:
- Every screen has one primary action and a way back.
- Ask only what shapes later steps; defer the rest.
- Branch early, then each branch gets its own tailored screens (invite-your-team page for managers; set-up page for solo users).
- Show progress; use sensible defaults; keep forms short with proper autocomplete.

## 5. Engagement and retention framework (use ethically)

Six steps from open to habit:

1. **The Itch (trigger).** External triggers (notifications, badges) start the habit, but internal triggers (boredom, curiosity, feeling behind) sustain it. Write down the feeling your app answers; craft notifications that speak to that feeling, not "we miss you".
2. **The Lazy Thumb (ease).** Motivation fluctuates; ease you can control. Identify the core action, count the steps, cut to one. Make its button the largest thing on screen, at the bottom within reach. Lower the bar for what counts as done (a streak that counts one lesson, not a full goal).
3. **The Paved Path (defaults).** People take what is preselected. Show the one thing that matters on open; give every decision a good default; avoid menus-first home screens.
4. **The Slot Machine (variable reward).** Predictable rewards fade (the tenth badge means nothing). Vary timing and size of rewards so users cannot predict them, but deliver often enough to feel worthwhile.
5. **The Bottomless Pit (no dead ends).** List every dead end: end of list, empty search, finished lesson, error state. Make each lead somewhere useful (related results, next lesson, what's next). 
6. **The Piggy Bank (investment).** Each use should leave something behind: preferences, history, playlists, progress, connections, personalization. Ask: if the user uninstalled today, would they lose anything?

Ethics: apply these to help people accomplish what they came for. Do not remove stopping cues for products that harm time or wellbeing, do not exploit compulsion for vulnerable audiences, always offer clear exits and respect user control. Prefer streaks that forgive, rewards that matter, and notifications that are honest and useful.

## 6. Copy and microcopy

- Headline: one promise, concrete, in plain language.
- Buttons: verb + object ("Save changes", "Book a table"), not "Submit".
- Empty states: explain and offer the next step, with personality matching the genre.
- Errors: say what happened and how to fix it; never blame the user.
- Notifications: specific, timely, human.
- Sound like a person; avoid corporate speak.

## 7. Search and discovery UX example (travel/booking)

- Start from the user's intent: search. A search bar with destination, travelers, dates is the minimum viable design.
- Add intent #2 (browse): show listings. Add intent #3 (refine): filters.
- Listing cards: image, location, rating, price first; short descriptions only; detail view for the rest.
- Handle long names and bright images (truncate; circle behind icons).
- Prefer "Load more" to infinite scroll so footer and control remain reachable.
- Fonts, colors and icons change aesthetics; only new intents change functionality.


---

<!-- Part: modern-web-platform (references/modern-web-platform.md) -->

# Modern web platform rules (HTML, CSS, JS, accessibility, forms, performance)

Use native, current platform features before adding libraries. Check anything you are unsure about against the official specifications and browser documentation (WCAG 2.2, HTML Living Standard, CSS specs, browser compatibility tables). Features that are not yet widely available need feature detection and a graceful fallback unless the project states its own browser-support policy.

Framework notes: cast newly shipped HTML attributes instead of removing them when types lag, guard `window`/`HTMLElement` for SSR, generate per-instance IDs and anchor names, and keep `:root` and `@starting-style` rules top-level.

## HTML and semantics

- `<!DOCTYPE html>`, `<html lang="...">`, `<meta name="viewport" content="width=device-width, initial-scale=1">`. Never disable zoom.
- Landmarks: `header`, `nav`, `main` (one), `aside`, `footer`. Label multiple `nav`s (`aria-label="Primary"`). Use `<search>` for search/filter regions.
- One `h1` per view; sequential headings, never skipped; no fake headings made of `div`.
- `<button>` for actions, `<a href>` for navigation. Never `div role="button"` when a native element exists. Set `type="button"` on non-submit buttons in forms.
- Lists for lists (`ul`, `ol`, `dl`); real `table` with `caption`, `th scope` for data, never for layout.
- Prefer native elements: `<dialog>`, `<details>`, `popover`, `<select>`, `<input type=...>`, `<progress>`, `<meter>`.
- Don't add redundant ARIA (`nav role="navigation"`, `required aria-required`). Don't use `aria-hidden` or `role="presentation"` on focusable elements. When you do use ARIA, implement its full keyboard behavior.
- Images: always `alt`; `alt=""` for decorative; describe purpose not appearance; no "image of". Inline SVG: `role="img"` + title for meaningful, `aria-hidden="true"` for decorative.
- Page `<title>` unique and front-loaded; update it on SPA route changes. Iframes need `title`.

## Accessibility essentials

- Skip link before repeated navigation.
- Accessible names: native `label` with `for`/`id`; `aria-labelledby` over `aria-label` when visible text exists; visible text must be contained in the accessible name; don't use `title` or `placeholder` as the name; don't put role names or state in the label.
- Descriptions and errors via `aria-describedby`; announce dynamic messages with `aria-live`; `aria-invalid="true"` on failed fields.
- Keyboard: logical order, no positive `tabindex`, visible focus using `:focus-visible` (outline at least 3:1 contrast, with `outline-offset`), don't remove outlines without a replacement. Custom button-like elements: Enter on keydown, Space on keyup. `disabled` removes from focus; `aria-disabled="true"` keeps focus but you must block activation in JS.
- Target size at least 24x24 CSS px (44x44 on coarse pointers via `@media (pointer: coarse)`); enforce with `min-inline-size`/`min-block-size` or padding.
- Don't use `touch-action: none` for gestures; scope to `pan-y` or `pan-x`.
- Move focus into a dialog when it opens and back to the trigger on close.
- Don't use color alone; contrast 4.5:1 text, 3:1 large text and UI parts. Support Forced Colors: don't rely on shadows, gradients or background images for essential borders or state; use `border`/`outline` with system colors; use `forced-color-adjust: none` only where color is the information.
- Text spacing resilience: no fixed heights on text containers (use `min-block-size`); content must survive 200% text and 320px reflow.
- Respect `prefers-reduced-motion`, `prefers-contrast`, `prefers-color-scheme`, and OS text scale.

## Forms

- Wrap in `<form>` with `name`d controls; `method="POST"` for mutations or sensitive data; GET for idempotent search.
- Group with `fieldset` + `legend`. Visible `<label>` above text inputs; inline after checkbox/radio. Label-to-input gap smaller than gap between groups.
- Use correct `type`, `autocomplete` (`email`, `tel`, `current-password`, `new-password`, `one-time-code`, address and payment tokens), `inputmode`, `enterkeyhint`. Turn off autocorrect/capitalize/spellcheck on identifiers, emails, codes.
- No `type="number"` for card numbers, ZIPs, OTPs (use `inputmode="numeric"`).
- Mark required fields visually and with `required`. Validate after interaction (blur/submit), not on first keystroke; explain errors next to the field with text + icon; focus the first error on submit.
- Don't auto-submit on change of select/radio/checkbox. Don't visually reorder controls away from DOM order. Use actionable submit labels. Don't nest forms.
- Selection control choice: toggle/switch for immediate settings, checkbox for multi-select or consent, radio for 2-5 mutually exclusive options, select/combobox for long lists.
- Style natives before replacing them: `accent-color`, `color-scheme`, `::placeholder`, `::file-selector-button`; use `:user-invalid`/`:user-valid` for post-interaction styling.

## CSS

- Tokens as custom properties on `:root`; semantic layer on top of raw values. Use `light-dark()` for paired colors.
- Layout with Grid and Flexbox (`gap`), logical properties (`margin-inline`, `padding-block`, `inline-size`) for RTL.
- Responsive: container queries (`container-type: inline-size`, `@container`) for components; `clamp()` for fluid type and spacing; dynamic viewport units (`dvh`, `dvw`) instead of `vh`/`vw`; `aspect-ratio` on media to avoid layout shift.
- `:has()` to style parents from child state (for example `label:has(:checked)`), instead of JS toggling classes. Do not nest `:has()`.
- `:is()`/`:where()` to reduce repetition; CSS nesting for scoping; `@layer` for cascade control.
- Type: `rem` not `px` for font-size; unitless `line-height`; `text-wrap: balance` for headings, `pretty` for paragraphs (never on `*`); `overflow-wrap` for long strings.
- Color mixing: `color-mix(in oklab, ...)` for tints/shades; avoid raw lightness edits in oklch (gamut issues) and avoid `in oklch` when mixing with neutrals.
- Scroll: `scroll-snap` for carousels; scroll-driven animations for reveal and progress (with fallback); `scrollbar-color`/`scrollbar-width` for subtle styling that keeps contrast.
- Don't set `display` unconditionally on `dialog` (scope to `dialog[open]`).

## Overlays, menus, tooltips

- **Modal dialog:** `<dialog>` opened with `showModal()` or declaratively with `command="show-modal"` + `commandfor`. Native modal handles focus trapping, Esc, inert background, return focus; do not add `role="dialog"`, `aria-modal`, manual traps. Name it (`aria-labelledby`), `autofocus` the primary field (or the safe action in destructive confirms). Close with `<form method="dialog">` or `command="close"`. Dismissal via `closedby` (`any`, `closerequest`, `none`). Prevent background scroll with CSS (`overscroll-behavior`, `:has(dialog:modal)`), not `position: fixed` on body.
- **Non-modal panel:** `popover` attribute (`auto` for light dismiss, `manual` otherwise) with a visible close button. Use `popovertarget`/`commandfor` for invokers.
- **Anchored UI** (tooltip, dropdown, menu): CSS anchor positioning with `position-try` fallbacks; viewport-aware flipping; hover/focus tooltips must also work by keyboard and not hide content users need.
- **Entry/exit animation:** `@starting-style` for entry; `transition-behavior: allow-discrete` (separate declaration) and `overlay` for top-layer exit; wait for transition end before removing nodes. Always respect reduced motion and keep the final state visible.
- **Tabs:** `role=tablist/tab/tabpanel`, roving tabindex, arrow keys, Home/End; overflow strategies: scroll, "More" menu outside the tablist, or compress inactive tabs. Don't put padding/borders on the panel itself if using `hidden=until-found`.
- **Navbar:** semantic `nav` with list; narrow screens use popover menu, wide screens inline; mark current page with `aria-current="page"`.
- **Skeletons:** use for loading placeholders that match final layout; announce state via a polite live region; do not make skeleton-only markup load-bearing.

## Motion and transitions

- Animate `transform` and `opacity` (compositor-friendly); avoid animating layout properties on big areas.
- View Transitions for same-document and cross-document navigation (directional transitions for hierarchy). Use for state changes and route changes, keep durations short.
- Provide a pause control for auto-playing content longer than 5 seconds; never flash more than 3x per second; default to static with opt-in to motion when appropriate.
- Reduced motion: replace large movement with fades or instant changes; keep the final state.
- Give hover, press and focus feedback to every control (`transition` on `box-shadow`/`scale`, `:active` pressed state, `:focus-visible` ring); make interactions feel physical (linear() easing, motion opens from its trigger).

## UX patterns from the platform guidance

- **Don't interrupt.** No newsletter modals or interstitials on load. Legally required notices: small non-modal bar well under 15% of the viewport, with a text-labeled dismiss. Use blocking dialogs only for consequential actions.
- **Don't move content while reading:** reserve space for images/ads/embeds; don't insert content above the viewport.
- **Keep persistent bars compact;** hide or shrink headers on scroll when reading; put secondary content behind on-demand disclosure (popover, details).
- **Adapt to form factor:** size targets for input method, use container queries, respect safe-area insets, keep content clear of system UI.
- **Preference-aware:** theme, reduced motion, locale (`Intl` for dates, numbers, currency), data saver, offline resilience.
- **Guided navigation:** fast transitions that preserve scroll and input state; prefetch/prerender likely next pages (speculation rules).

## Performance (Core Web Vitals)

- **LCP:** identify the LCP element; `fetchpriority="high"` on the hero image; `<link rel="preload" as="image">` for CSS background heroes; never lazy-load the LCP image; serve responsive images (`srcset`, `sizes`, `<picture>`), modern formats (AVIF/WebP).
- **CLS:** `width`/`height` or `aspect-ratio` on all media; reserve space for embeds and dynamic content; stable font fallbacks (`size-adjust`, `font-display`).
- **INP:** break up long tasks (under 50 ms run sync; 50-250 ms slice with `scheduler.yield()`; over 250 ms move to a Worker); debounce handlers; avoid layout thrash; use `content-visibility: auto` for offscreen sections; defer non-critical JS; code-split.
- **Resources:** `loading="lazy"` for offscreen images/iframes; preconnect to critical origins; defer or isolate third-party scripts; font subsetting, `font-display: swap/optional`, preload critical fonts.
- Measure with Lighthouse, DevTools Performance, and field data; verify improvements.

## Security and privacy touchpoints for UI work

- Sanitize any user-generated HTML (use the platform Sanitizer API or a vetted library); never `innerHTML` untrusted strings.
- Prefer passkeys / WebAuthn flows for sign-in; use `autocomplete` tokens so password managers work.
- Request permissions (camera, mic, geolocation, notifications) in context, after a user gesture, with a clear reason and a graceful denial path.
- Collect the minimum data; make consent honest and reversible.

## Browser support policy

Default: use Baseline "widely available" features freely; for newer features, feature-detect and provide a graceful fallback or use `@supports`. If the user states a target (for example "Baseline 2024", "no polyfills"), follow it. Record the policy in the project instructions file.


---

<!-- Part: motion (references/motion.md) -->

# Motion, scroll experiences and mobile web craft

Anyone can make things move. Craft is knowing why, how much, and where to stop.

## 1. Why use motion (pick at least one, otherwise do not)

1. **Engage / delight**: memorable, joyful moments. Valid, but easy to abuse; keep restrained.
2. **Elevate perceived quality**: smooth, cohesive, intentional motion reads as craft and care, which builds trust. It only works alongside strong design, copy and product.
3. **Communicate**: demos, product walkthroughs, scroll storytelling, interactive 3D for products, animated diagrams that make abstract benefits tangible.
4. **Guide and persuade**: direct the eye, connect sections, show cause and effect, confirm actions, draw attention to the next step, give real-time feedback with a human touch.

Test: remove the animation for a day. If nobody would miss it, it should not come back.

## 2. Three principles

1. **Purpose.** Every animation serves a reason above. No purpose means noise.
2. **Brand expression.** Motion is the brand's body language: playful brands bounce and overshoot; technical brands are snappy and precise; luxury brands are slow and smooth. Define how your brand moves.
3. **Cohesion.** Use similar timing, easing and direction throughout; limit the number of animation types. Not everything has to repeat, but everything should feel part of one language.

## 3. Common mistakes

- Every element fades in as you scroll (distracting; some of the best sites animate only key graphics).
- Many things moving at once (one moving item in a grid is enough; the rest animate on hover).
- Scroll effects for their own sake that slow people down or block reading and scrolling.
- Fake preloaders that preload nothing.
- Long entrance animations before content; animation that delays the primary action.
- Motion without reduced-motion handling; flashing content.
- Animating layout properties on large areas; janky scrubbing.
- Different easing and duration for every element.

A site can win by being simple and fast: elegant, subtle motion that does not get in the way is often the most delightful.

## 4. Timing and easing defaults

- Micro (hover/press): 100-200 ms. Components (menus, tabs, toasts): 200-300 ms. Large (sheets, page transitions): 300-500 ms.
- Ease-out for entering; ease-in for leaving; custom or spring easing for physical feel; consistent tokens (`--dur-1..3`, `--ease-out`, `--ease-in`).
- Stagger lists by 30-60 ms, capped at about 300 ms total.
- Animate `transform` and `opacity`; avoid animating `width`, `height`, `top`, `left` on big areas; use `will-change` sparingly.
- Reduced motion: replace movement with fades or no motion; never rely on motion to convey information alone.

## 5. Motion identity (examples to define)

- One or two signature behaviors repeated: e.g. the section slides away and blurs slightly as the next one covers it; sections connect with a gradient transition; cards lift on hover; numbers count up.
- Directing the eye: sequence motion so the focal point is always clear (text first on landing, then the visual). Use motion to repair hard breaks between sections.
- Rotating content: auto-rotate important images on a timer with pause on hover/focus and manual controls; slight zoom-in on hover.
- Navigation: menus that animate in because space ran out; search bar that shrinks and expands on click; progressive disclosure.

## 6. Scroll-driven and video-scrub experiences

Product pages with exploded views or rotating objects are usually a pre-rendered video or image sequence scrubbed by scroll position, not a real-time 3D scene.

1. **Restraint first**: one typeface, a nearly monochrome palette with one accent, generous space. Motion on a weak layout only makes a weak design move more smoothly.
2. **Source**: generate or shoot start and end frames, then the transition between them; give references (images, sketches) rather than long text; once one frame is right, use it as the reference for the rest.
3. **Implementation**: extract frames or pre-buffer the video so every needed frame is ready (browsers scrub raw video poorly); use a scroll animation library to map scroll progress to frame index; render on canvas or image sequence; preload progressively with a poster image.
4. **Blend edges**: video/AI background colors rarely match the site background across screens; fade edges with a CSS gradient mask so rectangles never show.
5. **Fallbacks**: static poster for reduced motion, slow connections and small devices; do not block reading; keep the page usable without JavaScript.
6. **Performance**: compress aggressively, lazy-load, cap resolution on mobile, keep main thread free; test on low-end hardware.

## 7. Dashboard and product motion

Calm and functional: chart draw-in once, hover highlights (dim others), number tweens, optimistic list updates, skeleton shimmer, toast slide-in, popover/dialog fade-scale. No decorative parallax in tools.

## 8. Mobile web craft (responsive sites)

- Mobile is roughly half or more of traffic globally and often the only device; design mobile deliberately, not as a shrunken desktop.
- **Layout moves**: multi-column grids become 1-2 columns; horizontal centered hero with clear hierarchy (large headline, byline, one button); big / medium / small order of elements.
- **Directional cues**: illustrations and shapes that lead the eye toward the CTA.
- **Interactive layers still work on touch**: tap-to-expand plus icons, swipe/drag carousels, horizontal scroll sections with visible peek, scroll-triggered reveals, text that animates in per letter or line; remove hover-only affordances.
- **Menus**: hamburger or full-screen menu is accepted; place menu button in the thumb zone (bottom) when it is a primary control; keep contrast readable over video.
- **Hero video**: crop for portrait deliberately; overlay semi-transparent cards or a scrim at the bottom to ensure legibility.
- **Media**: portrait aspect ratios for people/fashion; consistent aspect ratios in galleries; high-quality crops.
- **Whitespace** still works on small screens: generous spacing creates a calm, premium feeling.
- **Type**: sensible point sizes (about 16px body minimum), good contrast, left-aligned ragged-right, short lines, large headlines.
- **Treat each section as a poster**: every viewport should look intentional on its own.
- **Put work up front**: for portfolios, show the work first and click for detail, instead of burying it under layers.
- **Layering and opacity**: reduce background image opacity as text appears; stepped borders and asymmetric layouts add delight; unusual layouts are possible on mobile when the grid is respected.
- **Test**: real devices, 320-430 px widths, landscape, large text, slow network.

## 9. Animation vocabulary and defaults (tell the agent precisely)

Agents do not know what you mean by "make it nice". Use exact words, then encode them as tokens:
- **Pop** (scale 0.95 -> 1 with fade, ease-out), **stagger** (30-60 ms between siblings, capped ~300 ms), **orchestrate/choreograph** (one element after another with a clear lead), **reveal**, **swap** (text or number cross-fades), **number tween**, **shared-element resize**, **skeleton-to-content fade**, **generation shimmer**.
- **Entry slower than exit.** Enter about 200-250 ms ease-out; exit about 100-150 ms ease-in. Keep every UI animation under 300 ms.
- Menus, tooltips and popovers: the first open may have a small delay; **subsequent opens while moving between triggers are instant** (no re-hover wait).
- Modals open fast, close fast; when content inside a modal changes size, **animate the container size** instead of jumping.
- Cards resize, badges and counters "pop in", notification badges scale in, text states swap with a short cross-fade, panels reveal with transform plus opacity.
- Use custom Bezier curves as tokens (`--ease-out`, `--ease-in`, `--ease-spring`); never browser-default `ease` everywhere.
- Taste: commit to one design paradigm (bold, calm, editorial...) and let motion, color and type follow it; gradients are fine when tasteful and consistent with the palette.


---

<!-- Part: mobile-and-data (references/mobile-and-data.md) -->

# Mobile apps, data-heavy UI, and AI interfaces

## Mobile and native-feeling apps

- **Use platform conventions for structure.** Native tab bar for 3-5 top-level destinations, native back/swipe-back, system sheets, system share, standard settings layout. Spend custom craft on the one screen that defines the product.
- **Thumb zone.** Primary action at the bottom, within one-handed reach. Top corners are the hardest to reach: keep destructive or rare actions there, not the core action.
- **Targets.** At least 44x44 pt (iOS) / 48x48 dp (Android) with spacing between neighbors.
- **Safe areas.** Respect notch, home indicator, keyboard and system bars. On the web use `env(safe-area-inset-*)`.
- **Keyboard.** Right keyboard type per field (email, numeric, search), correct return key label, scroll the focused field into view, never let the keyboard cover the primary button.
- **Gestures need alternatives.** Swipe actions must also exist as visible buttons or menu items. Do not hijack edge swipes.
- **One-handed forms.** One question per screen for long flows; large primary button pinned above the keyboard; progress indicator.
- **Permissions.** Ask in context, just before the feature is needed, after explaining the benefit; handle "denied" gracefully with a path to settings.
- **Offline and slow networks.** Show cached content, queue actions, label stale data, never show a blank spinner for more than about a second without skeletons.
- **Haptics and sound.** Light haptics to confirm toggles and completion; never as the only feedback; always optional.
- **Notifications are screens.** Specific, timely, human, actionable, and easy to turn off by category.
- **Widgets and glanceable surfaces.** About 2 seconds of attention: one number or one action, legible at arm's length.
- **Onboarding.** Show value first; defer account creation until the user has something to save; at most 3 intro screens or none; skip must always work.
- **Dynamic type.** Layouts must survive the largest accessibility text size; do not truncate essential content.
- **Dark mode and reduced motion** follow system settings by default.

## Data-heavy interfaces (dashboards, tables, analytics)

- **One hero number per view**, with context (change vs previous period, target, trend). A number without meaning is data, not information; add a plain-language takeaway.
- **Color encodes meaning.** Green good, red warning, neutral for the rest; always add an icon or text so it works without color. Use a colorblind-safe categorical palette (limit to about 6 series).
- **Pick the chart by the question.** Trend over time: line. Comparison: horizontal bars sorted by value. Part-to-whole with few parts: stacked bar or a single donut; many parts: bars. Relationship: scatter. Distribution: histogram or box plot. Avoid 3D, dual axes without clear labeling, and pie charts with more than 4 slices.
- **Honest axes.** Bars start at zero; label units; show the time range; annotate outliers and events.
- **Direct labels beat legends.** Label lines and bars at the mark when possible.
- **Tables.** Right-align numbers, left-align text, use tabular numerals, sticky header, sortable columns with `aria-sort`, row hover, adequate row height (40-48px), density toggle for power users, zebra only if rows are wide. Column priority on narrow screens: reflow to cards or allow horizontal scroll with a visible affordance.
- **Filters.** Show active filters as removable chips, provide "clear all", persist in the URL, show result counts, and never return a dead end: empty results suggest relaxing a filter.
- **States.** Skeletons shaped like final content, partial-failure per widget, last-updated time, and explicit empty states with the next step.
- **Density.** Dashboards use small type (mostly up to 24px for the largest number) and tight spacing, but keep contrast and 24px minimum targets.
- **Accessibility.** Give each chart a text summary and a data table alternative; do not rely on hover for essential values; support keyboard focus on data points when interactive.

## AI and conversational interfaces

- **Show the work in progress.** Stream responses, show a clear "thinking" or "working" state, and allow Stop at any time.
- **Set expectations.** Say what the assistant can and cannot do near the input; give 3-5 concrete example prompts for the empty state.
- **Make output editable and reversible.** Edit, regenerate, copy, undo; keep the user's original input.
- **Calibrate trust.** Cite sources, show uncertainty where relevant, and make verification one click away. Never present generated content as verified fact.
- **Confirm consequential actions.** Anything that sends, deletes, buys or publishes needs a preview and an explicit confirm.
- **Error and refusal states.** Explain plainly what happened and offer an alternative; never dead-end.
- **Respect control and privacy.** Show what data is used, allow clearing history, and avoid surprising memory or personalization.
- **Long-running tasks.** Show progress by named steps, allow leaving and returning, and notify on completion.
- **Accessibility.** Announce streamed content politely (`aria-live="polite"`, throttled), keep the input reachable, and preserve scroll position when new content arrives unless the user is at the bottom.


---

<!-- Part: context-and-inclusion (references/context-and-inclusion.md) -->

# Context, culture and inclusion

There is no one-size-fits-all design. Ask whose perspective you are taking, and whether it is the only one.

## 1. Know the audience context

Before choosing density, color, language and flow, answer:
- **Device and network**: mobile-first or mobile-only? Entry-level phones, small screens, slow or metered data, intermittent connectivity?
- **Literacy and language**: reading level, scripts, multiple languages, mixed-language users, voice use?
- **Culture**: color meanings, imagery, names, address and date formats, religious and regional norms, payment habits.
- **Digital familiarity**: first-time internet users vs power users; assisted use (a relative or agent operates the app).
- **Stakes and trust**: money, health, identity, government services.
- **Competition and expectation**: what familiar sites/apps do users already know?

State your answers as assumptions in the intent brief.

## 2. Information density is cultural and contextual

- In high-context cultures (many South and East Asian markets), users often prefer rich, dense pages with much information up front, and perceive complex layouts as less complex than low-context audiences do. Do not assume minimalism is universally better.
- Dense is not disorganized: use clear grouping, hierarchy, visible sections and consistent patterns so a lot of content stays scannable.
- Progressive disclosure is a tool, not a rule: sometimes users prefer to see everything at once; test both.
- Familiarity can outweigh modernization: a long-standing public or banking service may work better unchanged because people already know where things are. Changing a layout used by many people costs adaptation time; change deliberately, with transitions and communication.
- Start with what matters most: if most visitors come to see the menu, price list or status, put it first and defer promotions.

## 3. Low bandwidth, low-end devices, offline

- Performance is accessibility: small bundles, compressed images (AVIF/WebP), lazy loading, system fonts or subsetted web fonts, minimal third-party scripts, server-rendered content.
- Show something useful quickly; skeletons and cached content; avoid blocking on large hero videos; provide static posters; respect data-saver preferences.
- Offline-first where connectivity is unreliable: queue actions, sync later, show sync state.
- Track load time and response time as product KPIs; test on throttled networks and mid-range hardware.
- Light-weight alternatives: text-first fallback, no autoplay video, optional high-quality media.

## 4. Language, scripts and localization

- **Multilingual support**: design for translation from the start; language switcher visible and persistent; remember choice; use language names in their own script.
- **Fonts**: choose families with broad script coverage; verify rendering of every supported script.
- **Typography rules change by script**: do not apply negative letter-spacing to connected or complex scripts; increase line-height for scripts with tall marks (e.g. 1.6-1.8 for many Indic scripts); avoid italic and all-caps where they do not exist; avoid mixing script sizes carelessly; test truncation (`text-overflow`) with real strings.
- **Text expansion**: translated strings can be 30-200% longer; no fixed-width buttons or labels; avoid concatenating strings.
- **Right-to-left**: use logical CSS properties (`margin-inline`, `padding-block`, `inset-inline`), mirror layouts and directional icons, keep numbers and media controls correct.
- **Formats**: use locale-aware date, time, number, currency and plural formats via `Intl`; support local calendars and numerals when needed; accept varied phone number formats; allow single-name or long names; address forms that fit the country; flexible honorifics.
- **Plain language**: short sentences, everyday words, no jargon; instructions that can be understood by a first-time user; localized onboarding and walkthroughs; examples relevant to the user's life.

## 5. Low literacy and assisted use

- Icon + label together; large, clear targets; one task per screen; step indicators; audio or voice guidance and voice input where valuable; imagery that explains.
- Avoid text-only error messages; pair with an illustration or icon and a clear action.
- Offer help in several channels (phone, chat, in-person assist); allow a trusted person to help (assisted mode) without compromising privacy.
- Allow exploration without mandatory login (guest mode, previews); delay account creation until necessary.

## 6. Color and imagery across cultures

- Colors carry different meanings by region, religion and occasion (white as purity or mourning, red as luck or danger, bright colors at celebrations or at funerals in some places). Research your market; avoid gradients and palettes copied from other cultures without checking.
- Use imagery of people the audience recognizes; avoid stereotypes; show diversity in age, gender, ability and region.
- Symbols and gestures (thumbs-up, owls, hand signs, check/cross marks) vary in meaning.

## 7. Accessibility baseline (non-negotiable)

- Target **WCAG 2.2 AA** at minimum; test early and often with automated tools, manual checks, screen readers, voice control and, where possible, users with disabilities.
- Keyboard operability, visible focus, sufficient contrast, text resize to 200%, no reliance on color alone, target size at least 24 px (44 px recommended on touch), captions and transcripts for media, no flashing, reduced-motion support, clear error identification and recovery, consistent navigation, accessible authentication (no cognitive tests as the only option).
- Offer an accessibility statement and a feedback route; fix issues found before public launch.
- Inclusive design improves usability for everyone (temporary and situational limitations, glare, one hand, noise).

## 8. Trust for sensitive services

- Show clear ownership and contact information, privacy and data-use transparency with explicit consent, secure hosting indicators, minimal external links in apps, and consistent branding at every step.
- Prevent errors: validate, confirm, offer recovery; split long forms into sections with help at each step and save-and-resume.
- Support national or common sign-in options where relevant, with explicit consent screens.
- Avoid dark patterns especially with vulnerable users: assume lower familiarity with scams, so make real things recognizable and fake things hard to imitate.

## 9. Design for the full journey

Experience design is more than the screen: consider access to devices, shared phones, data cost, support channels, offline steps (paper forms, OTP by voice), delivery, and follow-up. Main quest: the interface. Side quests: understanding users and culture. Both are required.


---

<!-- Part: stacks (references/stacks.md) -->

# Stack adapters: use this skill with any tech stack

The design rules are stack-independent. Only the *expression* changes. Always: (1) detect the stack, (2) obey the project's existing conventions and component library, (3) translate tokens into the stack's native idiom, (4) use native accessibility primitives.

## 1. Detect first (run `python3 scripts/route.py --detect .`)

| Signal | Stack |
|---|---|
| `package.json` deps: react, next, remix, vite | React / Next / Remix |
| vue, nuxt | Vue / Nuxt |
| svelte, @sveltejs/kit | Svelte / SvelteKit |
| @angular/core | Angular |
| astro | Astro |
| solid-js, qwik, lit | Solid, Qwik, Lit |
| tailwindcss, `tailwind.config.*`, `@theme` in CSS | Tailwind |
| `components.json`, @radix-ui/*, @headlessui/*, @mui/*, chakra, antd | component libraries |
| `pubspec.yaml` | Flutter |
| `*.xcodeproj`, `Package.swift` | SwiftUI / UIKit |
| `build.gradle*` with compose | Jetpack Compose |
| `react-native`, `expo` in package.json | React Native |
| `composer.json` (laravel), `Gemfile` (rails), `manage.py` (django), `*.blade.php`, `*.erb`, `*.html` templates | server-rendered |
| `electron`, `tauri` | desktop web shells |
| `.csproj` with WPF/WinUI/MAUI/Avalonia | .NET desktop/mobile |
| nothing | plain HTML/CSS/JS (default) |

If a design system or component library is already installed, **use its components and tokens**; extend, never fork or restyle from scratch.

## 2. Token translation

Define tokens once (see `assets/tokens.css`), then map:

| Concept | Web (CSS) | Tailwind v4 | Tailwind v3 | React Native | Flutter | SwiftUI | Compose |
|---|---|---|---|---|---|---|---|
| color | `--brand` | `@theme { --color-brand }` | `theme.extend.colors` | theme object | `ColorScheme` / `ThemeExtension` | Asset catalog color / `Color` extension | `MaterialTheme.colorScheme` |
| spacing | `--space-*` | `--spacing` scale | `theme.spacing` | constants | `EdgeInsets` consts | `CGFloat` constants | `Dp` constants |
| type | `--text-*` | `--text-*` | `fontSize` | `StyleSheet` / fonts | `TextTheme` | `Font` / Dynamic Type styles | `Typography` |
| radius | `--radius-*` | `--radius-*` | `borderRadius` | numbers | `BorderRadius` consts | `RoundedRectangle` | `Shapes` |
| dark mode | `light-dark()` / `prefers-color-scheme` | `dark:` variant | `dark:` | `useColorScheme` | `ThemeMode` | `colorScheme` environment | `isSystemInDarkTheme()` |
| motion | `--dur-*`, `--ease-*` | custom `transition` utilities | same | `Animated` / Reanimated config | `Duration`/`Curves` | `Animation` tokens | `tween`/`spring` specs |

Rule: no raw hex, magic spacing numbers or ad-hoc durations inside components; reference tokens.

## 3. Web frameworks

**Plain HTML/CSS/JS**: start from `assets/tokens.css` and `assets/components.css`; progressive enhancement; native elements first.

**React / Next / Remix**: component-per-pattern; keep interactive widgets in client components, static content on the server; use the framework's image and font optimizers (explicit sizes, priority for LCP); use primitive libraries (headless, Radix-style) for menus/dialogs/combobox accessibility; avoid state libraries for purely visual state (use CSS `:has`, `:focus-within`, `[data-state]`); use `useId` for label/description wiring; Suspense + skeletons for loading; avoid effects for derived layout; no `div onClick`.

**Vue / Nuxt**: SFC with scoped styles plus global tokens; `v-model` with native inputs; Teleport for overlays; `<Transition>` honors reduced motion by CSS; generate ids with `useId`.

**Svelte / SvelteKit**: use actions for focus trap/outside click only when native `dialog`/`popover` is not enough; transitions with `prefers-reduced-motion` guard; stores for theme.

**Angular**: use CDK a11y primitives (focus trap, live announcer, overlay); Material or project library tokens; `ngOnPush`-friendly state; reactive forms with accessible error messages.

**Astro and static sites**: ship zero JS by default; islands only for interactivity; image component with dimensions; view transitions with fallback.

**Tailwind**: define your palette and radius in the theme, **do not keep default indigo/violet**; encode states with variants (`hover:`, `focus-visible:`, `aria-[expanded=true]:`, `data-[state=open]:`, `motion-reduce:`); extract repeated class combos into components, not `@apply` sprawl; keep tokens in CSS variables so non-Tailwind code shares them.

**Component libraries (shadcn-style, MUI, Chakra, Ant, Bootstrap)**: customize through their theme layer first (tokens, variants), then wrapper components; never leave library defaults unchanged for brand-level screens (default look is a slop tell); verify keyboard and focus behavior is preserved after customization.

**Server-rendered (Laravel, Rails, Django, .NET)**: semantic templates with partials per component; progressive enhancement with the framework's lightweight JS (Hotwire/Livewire/HTMX/Alpine) for optimistic UI and partial updates; server-side validation messages rendered next to fields with the same markup as client-side errors; CSRF-safe forms; localization through the framework's i18n.

**Desktop web shells (Electron/Tauri)**: respect platform conventions (menu bar, window controls, shortcuts); no hover-only; high-DPI assets; native context menus where possible.

## 4. Mobile and native

**React Native / Expo**: `Pressable` with `accessibilityRole`, `accessibilityLabel`, `hitSlop` for 44 pt targets; `SafeAreaView`/insets; `KeyboardAvoidingView`; `useColorScheme`; `FlatList` virtualization; Reanimated for 60 fps motion with reduce-motion check (`AccessibilityInfo`); platform-specific back and navigation conventions.

**Flutter**: `ThemeData` + `ColorScheme.fromSeed` customized, `ThemeExtension` for custom tokens; `Semantics`; `MediaQuery.textScalerOf` for text scaling; `LayoutBuilder` for adaptive layouts; `SafeArea`; respect `MediaQuery.disableAnimations`.

**SwiftUI / UIKit**: semantic colors and asset catalog, Dynamic Type (`.font(.body)`), `accessibilityLabel/Hint/Traits`, 44 pt minimum, system components (tab bar, navigation stack, sheets) for conventions, `@Environment(\.accessibilityReduceMotion)`, haptics with `UIImpactFeedbackGenerator`, safe areas.

**Jetpack Compose**: `MaterialTheme` with custom `ColorScheme`/`Typography`/`Shapes`; `Modifier.semantics`; `minimumInteractiveComponentSize`; `WindowSizeClass` for adaptive layouts; `LocalReduceMotion` equivalents; edge-to-edge insets.

**.NET (WPF, WinUI, MAUI, Avalonia)**: resource dictionaries/styles as tokens, automation properties for accessibility, high-contrast theme support, DPI scaling.

**Games / 3D / WebGL**: HUD readable at distance, safe zones, controller and keyboard navigation, text scaling and colorblind modes, reduced motion/camera shake toggles; do not put essential UI inside the 3D scene without an accessible alternative.

## 5. Agent environments

The skill is plain Markdown plus Python 3 stdlib scripts, so it works in any agent:

| Environment | Entry |
|---|---|
| Skill-folder agents | install folder; `SKILL.md` loads on demand |
| `AGENTS.md`-reading agents | drop the single-file edition in the project root |
| IDE rules (Cursor, Copilot, Windsurf, etc.) | save the single-file edition as that tool's rules file |
| Chat-only | paste `SKILL.md` (core) and the references the task needs |
| Agents without a shell | skip scripts; apply the checklists manually |
| Agents with a browser or Playwright | run `scripts/uxtest.py` for rendered tests |

Never assume a framework: ask the repo, not your memory.


---

<!-- Part: agent-ux-testing (references/agent-ux-testing.md) -->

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


---

<!-- Part: principles (references/principles.md) -->

# Principles: laws of UX, psychology, and trust

Use these as lenses for decisions and critique. Each entry: the idea, then what to do.

## Perception and layout laws

- **Law of Proximity.** Things close together are read as related. Put smaller gaps within a group than between groups (label closer to its input than to the previous field; heading closer to subtext than to the buttons).
- **Law of Common Region.** Items inside a shared boundary (card, container, background) read as a group. A container around "Drinks" and "Food" but not "Dessert" tells users they belong together.
- **Law of Similarity.** Similar-looking things read as the same kind. Style all links, nav items and buttons consistently; make differences meaningful.
- **Law of Uniform Connectedness.** Elements joined by lines, color or frames read as more related than unconnected ones. Use it to connect steps, timelines, and grouped controls.
- **Law of Prägnanz.** People interpret complex shapes in the simplest way. Prefer simple forms, clean alignment and clear structure.
- **Von Restorff (isolation) effect.** The one item that differs is remembered. Make the key action distinct, and keep everything else similar. If everything is special, nothing is.
- **Aesthetic-Usability Effect.** Pleasant design is perceived as easier to use and gets more forgiveness. Craft matters, but it does not rescue a useless product.

## Cognition and decision laws

- **Hick's Law.** Decision time grows with number and complexity of choices. Reduce options, group them, break complex tasks into steps, highlight a recommended option.
- **Miller's Law.** Working memory holds about 7 (plus or minus 2) items. Chunk content into groups; do not rely on users remembering across screens.
- **Cognitive load and fluency.** Easy-to-process interfaces feel more trustworthy and higher quality. Remove what is not needed, use white space, one goal per section, predictable navigation.
- **Occam's Razor.** Among designs that work equally well, choose the one with the fewest assumptions and elements.
- **Pareto Principle (80/20).** A minority of features/users/causes drive most results. Spend design effort on the flows most users use.
- **Serial Position Effect.** First and last items are remembered best. Put the most important items at the start or end of lists and navs; least important in the middle.
- **Zeigarnik Effect.** Unfinished tasks are remembered. Progress bars, checklists, "2 of 5 steps done" encourage completion. Use honestly.
- **Peak-End Rule.** People judge an experience by its peaks and its ending. Design delightful peaks (a satisfying confirmation, a celebratory success) and a strong ending (clear completion screen with next step).
- **Parkinson's Law.** Work expands to fill the time available. Give deadlines and time-boxes (for design practice, and for users, such as short sessions).
- **Tesler's Law (conservation of complexity).** Some complexity cannot be removed, only moved. Absorb it in the system (smart defaults, automation) rather than pushing it onto users.
- **Postel's Law.** Be liberal in what you accept, conservative in what you send. Accept messy input (phone formats, spaces, casing), normalize it, and give clear feedback.

## Motor and speed laws

- **Fitts's Law.** Time to hit a target depends on distance and size. Make important targets large and close to where the pointer or thumb already is. On phones put the main action low on screen in the natural thumb arc; do not crowd it with equally sized links.
- **Doherty Threshold.** Productivity soars when system and user respond within about 400 ms. Respond fast; use optimistic UI, skeletons and progress for slower work.
- **Jakob's Law.** Users spend most of their time on other sites and apps and expect yours to work the same. Follow conventions (cart top right, logo goes home, standard tab bar, back button), differ only where it earns something.

## First impressions

- **Halo effect.** Users form an opinion in about 50 ms and it colors everything after. The above-the-fold area carries disproportionate weight. A professional, clean, high-quality first view raises perceived quality of the whole product; a cluttered or low-quality one creates a negative halo.
- Design the hero around one intended feeling (calm, confidence, excitement). Use high-quality imagery, a focal point not obstructed by text, a calm background so text stays legible, short headline, short subtext, one primary CTA.

## Trust and persuasion (use honestly)

- **Social proof at the moment of doubt.** Put reviews, counts and testimonials next to the action (add-to-cart, sign-up button), not only on a separate testimonials page. Proof that mirrors the visitor (same industry, same role, same problem) beats a famous but unrelated logo.
- **Authority.** Real credentials (certifications, press, awards, client results) placed close to the ask raise trust in everything else. Hollow or unverifiable badges backfire.
- **Smart defaults (paved path).** Most people keep the pre-selected option. Choose defaults that serve the user: the plan that fits most people, annual vs monthly only when it truly benefits them, next lesson pre-loaded. Never pre-tick consent to something unwanted.
- **Decoy / comparison effect.** People judge value by comparison. Arrange pricing tiers on purpose so the best-value option looks like what it is. Do not build a deceptive decoy.
- **Pratfall effect.** Small honest imperfections increase believability. Show the real review average including middling reviews and how the company responded; say who the product is not for.
- **Respect framing.** The premium feeling comes from respecting the visitor's time (clarity), intelligence (craft), and emotions (moments of delight), not from tricks.

## Bias and evidence

- **False consensus.** Designers assume others think like them. You, your team and your design-Twitter audience are not the users.
- **Curse of knowledge.** You cannot un-know your product. Watch beginners; every hesitation is a finding. Around five users reveal most usability problems.
- **Trust numbers over opinions.** Name one metric before designing; ship variants; let data pick. The simplest, plainest variant often wins (a simple photo beat a produced video in one famous campaign test).
- **Complaints are about function.** Reviews cluster around "broken", "crashes", "doesn't do what I need"; visual polish complaints are rare. Prioritize reliability and clarity.

## Using the laws in critique

When reviewing a screen, ask in order:
1. Intent: does it serve the main user intent immediately?
2. Hierarchy: what is the first, second, third thing the eye sees? Is that the right order?
3. Grouping: do proximity, regions and similarity show the right relationships?
4. Choice load: are there too many options or competing actions?
5. Convention: where did we break a convention, and what did we gain?
6. Reach and speed: is the main action large, near, and fast?
7. Trust: is proof or credibility present where doubt occurs?
8. Ending: is the success state a satisfying peak with a next step?


---

<!-- Part: process (references/process.md) -->

# Process: learning, practice, critique, testing

How to get better at design yourself, and how an agent should critique and iterate on a design.

## Train the eye

Before designing, deconstruct good designs. Pick a site you like and annotate:
- Zones: nav, text block, visual, proof/stats.
- Spacing between each element (what groups with what).
- Text length (headline words, subtext words).
- How the image is composed (where is the focal point, what is clear space).
- Where hierarchy uses color/opacity instead of size.

Build a **swipe file**: about 20 hero sections and feature sections that inspire you (from curated UI libraries, design showcase sites, Pinterest, real products). Annotate several. Patterns you will notice: proximity, contrast, consistency, hierarchy.

## Build the skill

- **Clone, do not redesign.** Copy a design you love pixel by pixel: card gaps, nav height, button padding, type sizes. You are forced to notice details. Do it for a hero, then its feature section, then a second site with a completely different layout.
- There are only a handful of layout options at each step; list them (hero: text-left/image-right, full-bleed, text-top/image-bottom; text alignment: centered, left, split; visual: framed, full-bleed, carousel).
- Choose by content job, not preference.

## Think like a designer (UI vs UX)

- **UI = flavor.** Restyle one layout twice: warm and friendly (warm background, colorful visuals, round corners, large bubbly buttons) and modern and professional (less rounded, less color, premium imagery, noise).
- **UX = thought process.** Take a flow (onboarding) and design the branching screens: team invite page for managers; solo setup page for individuals.

## 28-day roadmap

- **Week 1: train the eye.** Swipe file of 20 sections; annotate a few.
- **Week 2: build the skill.** Clone one hero exactly; clone its feature section; clone a second site with a different layout.
- **Week 3: UI flavor.** Restyle a layout twice (warm/friendly and modern/premium).
- **Week 4: UX thinking.** Design the two screens where an onboarding journey splits.
- Do not build a portfolio yet. Your taste will change within a couple of months; focus on skill.
- Ongoing: one screen per day under a 2-hour limit; most will be bad, and that is the point.

## Critique protocol (for agents reviewing a UI)

1. **State the intent** the screen should serve.
2. **Squint test:** blur or shrink the screenshot. What stands out first? Is it right?
3. **Hierarchy pass:** ensure 1 primary, limited secondary, quiet tertiary.
4. **Grouping pass:** are gaps meaningful? Any lonely or ambiguous items?
5. **Consistency pass:** type sizes, radii, icon style, spacing from the token set?
6. **State pass:** hover/focus/disabled/loading/empty/error present?
7. **Content stress pass:** long names, missing images, 0 items, 500 items, RTL, large text.
8. **A11y pass:** keyboard walkthrough, contrast, names, motion.
9. **Performance pass:** LCP element, layout shift, long tasks.
10. **Findings:** list issues by severity (blocker, major, minor, polish), each with the fix.

## Redesign / teardown workflow (for an existing site)

1. Diagnose: who is it for, what does it promise, does the design show that? Look for generic copy, missing imagery, robotic feel.
2. Establish visual identity: moody/warm/premium direction; palette from imagery; accent colors; fonts (add serif for personality if appropriate); icon style; logo placement; texture.
3. Frankenstein a wireframe from reference sections; strip to boxes.
4. Section by section: background (image or brand color + noise), type and subtext, rounded buttons, layered imagery, vignette.
5. Vary section treatments (dark + image + noise for storytelling sections, cream + graph-paper texture + big images for feature sections) while keeping one identity.
6. Add motion identity (for example sections sliding away with blur as the next one covers them; auto-rotating key images with zoom on hover).
7. Verify with a squint test, reduced motion, mobile, and performance.

## Testing with people

- Define the metric first (signup rate, activation, retention, core-flow conversion).
- Hand the product to five people who have never seen it. Say nothing, ask no leading questions, do not help. Note where they hesitate or misread. Fix; retest.
- A/B test meaningful alternatives; ship the winner, even if it is not yours.
- Watch reactions, not stated opinions (people say it is great to be polite).

## Output formats an agent can produce

- **Design brief** (Phase 0 block) and **design language file** (`DESIGN.md`: genre, feeling, palette tokens, type scale, spacing, radii, shadows, motion, voice, do/don't).
- **Wireframe** as annotated Markdown or simple HTML.
- **Working UI** in the project's stack with tokens first, then components, then pages.
- **Review report** following the critique protocol.

### DESIGN.md template

```md
# Design language: <product>
Genre: <quiet|character|atmosphere|data|loud> | Feeling: <2-3 words>
Audience & context: <who, device, situation>
Core action: <metric>

## Color (light / dark)
bg, surface, text, text-muted, border, primary, primary-contrast, accent, success, warning, danger

## Type
Family: <sans> (+ <serif> for <where>)
Scale (rem): 0.875, 1, 1.125, 1.5, 2, 3, 4.5 | line-height 1.5 body, 1.1-1.2 display, tracking -2%..-3% display

## Space & shape
Spacing: 4 8 12 16 24 32 48 64 96 | Radius: <sm md lg full> | Shadow: <levels>

## Imagery & icons
<photo style, illustration style, icon set & stroke>

## Motion
Durations: 150 / 250 / 400 ms | Easing: <named> | Signature: <1-2 repeated patterns> | Reduced-motion: <rule>

## Voice
<3 adjectives, example headline, example error, example empty state>

## Rules
Do: ...   Don't: ...
```

## Break test and variants

- **Break test**: after building, try to break the UI: very long text, many items, empty and one item, tiny screens (320), large text, missing images, slow network. Then fix with truncation (`text-overflow: ellipsis`, `line-clamp`), restricted heights with scroll, wrapping, minimum widths and placeholders.
- **Variants**: when a screen matters, produce 3-4 genuinely different variants (layout, density, emphasis) before choosing; state the trade-off of each in one line.
- **Better layout pass**: look specifically for spacing inconsistency, misalignment and uneven gaps; fix with tokens.
- **Learn from past sessions**: reread earlier design decisions in the project (DESIGN.md, past components) and keep new work consistent; suggest missing animations and states.


---

<!-- Asset: assets/tokens.css -->

```css
/* Anogre Ultimate UI/UX - starter design tokens.
   Copy, then change the brand values. Everything else derives from tokens. */

:root {
  color-scheme: light dark;

  /* Brand (edit these first) */
  --brand-light: oklch(48% 0.19 265);
  --brand-dark:  oklch(78% 0.13 265);
  --accent-light: oklch(62% 0.17 45);
  --accent-dark:  oklch(78% 0.14 55);

  /* Semantic colors: pair with an icon or text, never color alone */
  --bg:        light-dark(#ffffff, #0f1115);
  --surface:   light-dark(#f6f7f9, #171a20);
  --surface-2: light-dark(#eceef2, #1f242c);
  --text:      light-dark(#14161a, #eceef2);
  --text-muted: light-dark(#4b5160, #aab1bf);      /* keep >= 4.5:1 on bg */
  --border:    light-dark(#cdd1d9, #343b47);        /* keep >= 3:1 for control edges */
  --brand:     light-dark(var(--brand-light), var(--brand-dark));
  --on-brand:  light-dark(#ffffff, #0f1115);
  --accent:    light-dark(var(--accent-light), var(--accent-dark));
  --success:   light-dark(#14753a, #5fd08a);
  --warning:   light-dark(#8a5a00, #f0c05a);
  --danger:    light-dark(#b3261e, #ff8a80);
  --focus:     light-dark(#1a56db, #8ab4ff);

  /* Type: fluid, rem-based */
  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-display: var(--font-sans);
  --font-mono: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
  --text-sm:  0.875rem;
  --text-base: 1rem;
  --text-lg:  1.125rem;
  --text-xl:  clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem);
  --text-2xl: clamp(1.5rem, 1.2rem + 1.2vw, 2rem);
  --text-3xl: clamp(2rem, 1.4rem + 2.4vw, 3rem);
  --text-4xl: clamp(2.5rem, 1.2rem + 5vw, 4.5rem);
  --leading-body: 1.5;
  --leading-display: 1.1;
  --tracking-display: -0.025em;
  --measure: 66ch;

  /* Space: 4-pt scale */
  --space-1: 0.25rem; --space-2: 0.5rem;  --space-3: 0.75rem; --space-4: 1rem;
  --space-6: 1.5rem;  --space-8: 2rem;    --space-12: 3rem;   --space-16: 4rem; --space-24: 6rem;

  /* Shape and depth */
  --radius-sm: 0.375rem; --radius-md: 0.75rem; --radius-lg: 1.25rem; --radius-full: 999px;
  --shadow-1: 0 1px 2px rgb(0 0 0 / 0.06), 0 2px 8px rgb(0 0 0 / 0.06);
  --shadow-2: 0 8px 30px rgb(0 0 0 / 0.14);

  /* Motion */
  --dur-1: 120ms; --dur-2: 220ms; --dur-3: 380ms;
  --ease-out: cubic-bezier(0.2, 0.7, 0.2, 1);
  --ease-in:  cubic-bezier(0.6, 0, 0.8, 0.3);

  /* Layers */
  --z-sticky: 10; --z-popover: 50; --z-modal: 100; --z-toast: 200;

  /* Targets */
  --target-min: 2.75rem; /* 44px */
}

*, *::before, *::after { box-sizing: border-box; }

html { accent-color: var(--brand); -webkit-text-size-adjust: 100%; }

body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font: var(--text-base)/var(--leading-body) var(--font-sans);
  text-rendering: optimizeLegibility;
}

h1, h2, h3 { line-height: var(--leading-display); letter-spacing: var(--tracking-display); text-wrap: balance; }
p, li { text-wrap: pretty; max-inline-size: var(--measure); }
img, video, svg { max-inline-size: 100%; block-size: auto; }

:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }

button, [role="button"], input, select, textarea { font: inherit; }
button, .btn {
  min-block-size: var(--target-min);
  padding-inline: var(--space-6);
  border: 1px solid transparent;
  border-radius: var(--radius-md);
  background: var(--brand);
  color: var(--on-brand);
  cursor: pointer;
  transition: background-color var(--dur-1) var(--ease-out), scale var(--dur-1) var(--ease-out), box-shadow var(--dur-1) var(--ease-out);
}
button:hover { box-shadow: var(--shadow-1); }
button:active { scale: 0.98; }
button:disabled, button[aria-disabled="true"] { opacity: 0.55; cursor: not-allowed; box-shadow: none; }

input, select, textarea {
  min-block-size: var(--target-min);
  padding: var(--space-2) var(--space-3);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--surface);
  color: var(--text);
}
input:user-invalid, textarea:user-invalid { border-color: var(--danger); }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}

@media (forced-colors: active) {
  button, input, select, textarea { border: 1px solid ButtonText; }
}

```

<!-- Asset: assets/enhance.js -->

```js
/* Progressive enhancement: adds accessible copy buttons to code blocks and [data-copy] elements.
   No dependencies. Include with a script tag (defer) pointing at this file
   Styles live in components.css (.copy-btn, .code-block). */
(function () {
  "use strict";
  var ICON_COPY = '<svg viewBox="0 -960 960 960" width="18" height="18" fill="currentColor" aria-hidden="true" focusable="false"><path d="M360-240q-33 0-56.5-23.5T280-320v-480q0-33 23.5-56.5T360-880h360q33 0 56.5 23.5T800-800v480q0 33-23.5 56.5T720-240H360Zm0-80h360v-480H360v480ZM200-80q-33 0-56.5-23.5T120-160v-560h80v560h440v80H200Zm160-240v-480 480Z"/></svg>';
  var ICON_CHECK = '<svg viewBox="0 -960 960 960" width="18" height="18" fill="currentColor" aria-hidden="true" focusable="false"><path d="M382-240 154-468l57-57 171 171 367-367 57 57-424 424Z"/></svg>';
  var live = document.createElement("div");
  live.setAttribute("role", "status"); live.setAttribute("aria-live", "polite");
  live.style.cssText = "position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap";

  function textOf(el) {
    var t = el.getAttribute("data-copy-text");
    if (t == null) t = (el.querySelector("code") || el).textContent;
    t = t.replace(/\n$/, "");
    if (el.hasAttribute("data-strip-prompt") || /^\s*\$ /m.test(t) && el.hasAttribute("data-shell")) t = t.replace(/^\s*[$#] /gm, "");
    return t;
  }
  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (res, rej) {
      var ta = document.createElement("textarea"); ta.value = text; ta.setAttribute("readonly", "");
      ta.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy") ? res() : rej(); } catch (e) { rej(e); } document.body.removeChild(ta);
    });
  }
  function makeButton(getText, label) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "copy-btn"; b.setAttribute("aria-label", label || "Copy to clipboard");
    b.innerHTML = ICON_COPY + '<span class="copy-btn__label">Copy</span>';
    b.addEventListener("click", function () {
      copy(getText()).then(function () {
        b.innerHTML = ICON_CHECK + '<span class="copy-btn__label">Copied</span>'; b.setAttribute("data-state", "copied");
        live.textContent = "Copied to clipboard";
      }, function () { live.textContent = "Copy failed. Select the text and copy manually."; });
      setTimeout(function () { b.innerHTML = ICON_COPY + '<span class="copy-btn__label">Copy</span>'; b.removeAttribute("data-state"); }, 1800);
    });
    return b;
  }
  function init() {
    document.body.appendChild(live);
    document.querySelectorAll("pre").forEach(function (pre) {
      if (pre.closest(".code-block") || pre.hasAttribute("data-no-copy")) return;
      var wrap = document.createElement("div"); wrap.className = "code-block";
      pre.parentNode.insertBefore(wrap, pre); wrap.appendChild(pre);
      wrap.appendChild(makeButton(function () { return textOf(pre); }, "Copy code"));
    });
    document.querySelectorAll("[data-copy]").forEach(function (el) {
      if (el.querySelector(".copy-btn") || el.matches("pre")) return;
      el.classList.add("copyable");
      el.appendChild(makeButton(function () { return textOf(el); }, "Copy " + (el.getAttribute("data-copy") || "value")));
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();

```
