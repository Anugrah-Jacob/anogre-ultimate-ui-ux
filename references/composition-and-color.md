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
