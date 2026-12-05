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
