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
