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
