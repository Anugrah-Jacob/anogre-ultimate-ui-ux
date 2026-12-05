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
