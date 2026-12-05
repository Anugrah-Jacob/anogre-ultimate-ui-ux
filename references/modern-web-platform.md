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
