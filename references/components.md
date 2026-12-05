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
