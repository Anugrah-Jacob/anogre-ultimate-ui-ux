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
