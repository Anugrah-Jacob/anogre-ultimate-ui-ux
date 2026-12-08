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
