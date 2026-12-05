# User behavior, expectations and reactions

Good UX designs for what people do before they think. Users decide in milliseconds, act on habit and expectation, rarely read, and react emotionally to anything that breaks their prediction. Design the *reaction*, not just the screen.

## 1. What users do automatically

- **Judge in ~50 ms.** The first view sets a quality and trust verdict that later content rarely changes. Above-the-fold polish, clarity and relevance matter most.
- **Scan, do not read.** Eyes jump to large, high-contrast, isolated things, then headings, then the first words of lines. Layouts are scanned in an F-pattern (text-heavy) or Z-pattern (sparse, marketing). Put the point in the first 2-3 words of headings, labels and links.
- **Brightness beats hue.** The eye catches differences in lightness faster than differences in color. Two colors with equal brightness look the same weight; neon text on a saturated background is unreadable.
- **Satisfice.** People click the first option that seems good enough, not the best. Make the right option the first reasonable one.
- **Muddle through.** People never read instructions, guess, and keep going until something breaks. Interfaces must be forgiving of guesses (undo, clear errors, safe defaults).
- **Click first, think later.** If something looks clickable they click it; if it does not respond, they click again and then assume it is broken.
- **Ignore anything that looks like an ad or boilerplate** (banner blindness): full-width promo strips, cookie bars, generic badge rows, stock-looking art.
- **Follow visual direction.** Faces look at things, arrows, lines, roads and edges steer the eye. Gaze direction in photos steers attention toward or away from your CTA.
- **Stay on the paved path.** The preselected, largest, first or already-playing option wins. Anything off the path costs effort.
- **Rely on habit.** Spent most of their time elsewhere, so they expect your product to behave like others (Jakob's law).
- **Feel first, rationalize later.** Emotion (trust, anxiety, delight, irritation) is set before reasoning and colors it.

## 2. The expectation contract

Every element makes an implicit promise. Break it and users feel doubt, even without knowing why.

| Element | Expected behavior | Violation reaction |
|---|---|---|
| Logo | goes home | lost, distrust |
| Underlined / colored text | link, opens in same tab | surprise if new tab or no navigation |
| Button | does something now, visibly | click again, rage clicks |
| Primary button | the main, safe, forward action | wrong action, fear of clicking |
| Chevron / arrow | expands or points to where content appears | confusion if direction contradicts |
| Back button | returns to previous state with scroll/filters kept | feeling of loss, anger |
| Form submit | confirmation + what happens next | resubmits, anxiety about payment or data |
| Hover | reveals more, never required to proceed | locked out on touch |
| Toggle / switch | applies immediately | forgets to press Save |
| Trash / delete | recoverable, or asked first | panic if irreversible without warning |
| Loading | something is happening; time estimate for long waits | assumes freeze, leaves |
| Search | forgives typos, shows results fast, never empty without help | concludes the product lacks the item |
| "Free" | no card, no surprise | feels tricked, never returns |
| Cancel | works as easily as sign-up | resentment, chargebacks, public complaints |

Response-time expectations: about 100 ms feels instant; up to ~1 s keeps the flow of thought; over ~10 s attention is lost (show progress, allow leaving). Work slower than a second needs visible feedback; slower than three seconds needs progress.

## 3. Moment-by-moment reaction map

For each moment ask: *What is the user silently asking? What do they expect? How do they feel if it fails? What does the design do about it?*

| Moment | Silent question | Design response |
|---|---|---|
| Landing | "Is this for me? Can I trust it? What do I do?" | specific headline naming the audience and outcome, real imagery of the audience, one CTA, proof within view |
| First scroll | "Is there more worth my time?" | visible peek of next section, no fake bottom (hard background break), alternating rhythm |
| Hover / focus | "Is this clickable? What will happen?" | cursor, state change, tooltip for icons |
| Click | "Did it work?" | response within 100 ms (press state), then outcome |
| Form field focus | "What do they want, and why?" | clear label, example/hint, correct keyboard, justification for sensitive fields |
| Typing error | "Did I break it?" | validate after leaving field, not on first key; explain how to fix; keep what they typed |
| Submit | "Is it safe? What happens next?" | disable duplicate submits, show progress, confirm with outcome and next step |
| Waiting | "Is it stuck?" | skeletons, progress, optimistic UI, never blank |
| Error | "Is it my fault? Is my data safe?" | plain language, no blame, say data is safe if true, offer retry and alternative, keep input |
| Success | "Now what?" | confirm, then offer the single most useful next action (peak-end) |
| Empty state | "Did something break or is it just new?" | explain, one action, sample data or template |
| Delete / destructive | "Can I undo?" | prefer undo toast over confirm dialogs; confirm only when truly irreversible; name the thing being deleted |
| Paywall / limit | "Am I being trapped?" | show value used, price clearly, let them keep their data, no surprise blocks mid-task |
| Sign-up wall | "Why should I give you my email?" | let people explore first (guest/preview), ask late, ask little, offer provider sign-in |
| Permission prompt | "Why do you need this?" | ask in context after a gesture, state the benefit, handle "no" gracefully |
| Notification | "Is this for me, and is it useful?" | specific, timely, tied to their action; easy to tune or silence |
| Returning after absence | "Where was I?" | restore state, show what changed, resume the interrupted task (unfinished tasks are remembered) |
| Cancel / leave | "Can I leave easily?" | clear path, honest options (pause, downgrade), export data |

## 4. Cognitive biases as design tools (use honestly)

- **Loss aversion.** Losses weigh more than gains. Show what is saved or kept ("your 3 projects stay") rather than threatening loss. Never invent urgency.
- **Default / status quo.** People keep what is preselected. Preselect what you would recommend to a friend.
- **Anchoring and comparison.** The first number frames the rest; arrange plans so the best-value option is judged fairly.
- **Goal-gradient.** Effort increases as the goal nears. Show progress and start progress bars partially filled when earned.
- **Endowment and investment.** People value what they have set up. Let them personalize early (profile, preferences, saved items); make export easy so it is not a trap.
- **Choice overload (Hick).** More options slow decisions. Offer 3-5 meaningful options plus a recommended one.
- **Commitment ladder.** Small yes first (pick a topic, press one button), bigger asks later.
- **Reciprocity.** Give value before asking (free preview, useful output).
- **Social proof, authority.** Place real proof at the moment of doubt, near the action.
- **Curiosity gap and Zeigarnik.** Unfinished things pull people back: checklists, drafts, "2 of 5 done". Do not manufacture anxiety.
- **Peak-end.** Craft the best moment and the final moment of every flow.
- **Variable reward.** Unpredictable positive moments keep people engaged; use for delight, not compulsion.
- **Framing.** "Save 20%" vs "Lose 20%": choose honest framing consistent with the facts.

Hard line: if a tactic works only because the user does not notice it, or hurts them when noticed, do not use it.

## 5. Emotional context

Adjust tone, density and pacing to the user's state.

- **Anxious** (money, data, health, legal): calm layout, explicit confirmations, plain language, visible security and undo, no surprises, humans reachable.
- **Rushed** (commute, one hand): fewer steps, big targets, resumable work, bottom actions.
- **Frustrated** (after an error or failure): acknowledge briefly, fix quickly, no jokes, no marketing.
- **Curious / exploring**: browsing, previews, related items, no walls.
- **First-time**: guidance, defaults, examples. **Expert**: shortcuts, density, bulk actions, command palette, no hand-holding.
- **Interrupted**: autosave, drafts, restore position.
- **Low-trust / skeptical**: proof, specificity, honest limits, visible policies and contact.

## 6. The Expectation Table (required artifact)

Before building any flow, write this table for each screen or step. It forces prediction of subconscious behavior.

```
Screen / step:
User arrives with intent:                (what they want, in their words)
User expects to see:                     (based on habit and the previous step)
First thing their eye will hit:          (squint test; is it the right thing?)
User will probably do first:             (including the wrong thing)
What they will not notice or read:       (assume this; move key info out of it)
If it fails, they will feel/do:          (confusion, distrust, abandon, rage-click)
Design response:                         (one change that removes the risk)
```

Fill at least the 4 riskiest steps of a flow: first view, first action, first error, first success.

## 7. Recovery and forgiveness

- Prefer **undo** to **are you sure**. Confirmation dialogs get ignored; undo restores trust.
- Preserve user input on every failure; never clear a form on error.
- Errors say what happened, why if known, and the next step; no codes alone, no blame.
- Autosave long work; warn before leaving unsaved changes only when real changes exist.
- Make mistakes cheap: soft delete, version history, trash with retention, easy cancel.

## 8. Trust micro-signals

People infer trust from small cues: a real address or contact, named people, specific numbers instead of superlatives, consistent alignment and spacing, no broken images or layout jumps, fast load, https, readable policies, no pop-ups before value, consistent brand across steps (especially at payment), and honest limits ("not for X"). Sloppy detail (misalignment, mixed styles, placeholder text) reads as carelessness with their data or money.
