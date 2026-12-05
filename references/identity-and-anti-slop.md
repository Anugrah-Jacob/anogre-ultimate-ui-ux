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
