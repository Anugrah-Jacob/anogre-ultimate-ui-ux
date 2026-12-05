# Mobile apps, data-heavy UI, and AI interfaces

## Mobile and native-feeling apps

- **Use platform conventions for structure.** Native tab bar for 3-5 top-level destinations, native back/swipe-back, system sheets, system share, standard settings layout. Spend custom craft on the one screen that defines the product.
- **Thumb zone.** Primary action at the bottom, within one-handed reach. Top corners are the hardest to reach: keep destructive or rare actions there, not the core action.
- **Targets.** At least 44x44 pt (iOS) / 48x48 dp (Android) with spacing between neighbors.
- **Safe areas.** Respect notch, home indicator, keyboard and system bars. On the web use `env(safe-area-inset-*)`.
- **Keyboard.** Right keyboard type per field (email, numeric, search), correct return key label, scroll the focused field into view, never let the keyboard cover the primary button.
- **Gestures need alternatives.** Swipe actions must also exist as visible buttons or menu items. Do not hijack edge swipes.
- **One-handed forms.** One question per screen for long flows; large primary button pinned above the keyboard; progress indicator.
- **Permissions.** Ask in context, just before the feature is needed, after explaining the benefit; handle "denied" gracefully with a path to settings.
- **Offline and slow networks.** Show cached content, queue actions, label stale data, never show a blank spinner for more than about a second without skeletons.
- **Haptics and sound.** Light haptics to confirm toggles and completion; never as the only feedback; always optional.
- **Notifications are screens.** Specific, timely, human, actionable, and easy to turn off by category.
- **Widgets and glanceable surfaces.** About 2 seconds of attention: one number or one action, legible at arm's length.
- **Onboarding.** Show value first; defer account creation until the user has something to save; at most 3 intro screens or none; skip must always work.
- **Dynamic type.** Layouts must survive the largest accessibility text size; do not truncate essential content.
- **Dark mode and reduced motion** follow system settings by default.

## Data-heavy interfaces (dashboards, tables, analytics)

- **One hero number per view**, with context (change vs previous period, target, trend). A number without meaning is data, not information; add a plain-language takeaway.
- **Color encodes meaning.** Green good, red warning, neutral for the rest; always add an icon or text so it works without color. Use a colorblind-safe categorical palette (limit to about 6 series).
- **Pick the chart by the question.** Trend over time: line. Comparison: horizontal bars sorted by value. Part-to-whole with few parts: stacked bar or a single donut; many parts: bars. Relationship: scatter. Distribution: histogram or box plot. Avoid 3D, dual axes without clear labeling, and pie charts with more than 4 slices.
- **Honest axes.** Bars start at zero; label units; show the time range; annotate outliers and events.
- **Direct labels beat legends.** Label lines and bars at the mark when possible.
- **Tables.** Right-align numbers, left-align text, use tabular numerals, sticky header, sortable columns with `aria-sort`, row hover, adequate row height (40-48px), density toggle for power users, zebra only if rows are wide. Column priority on narrow screens: reflow to cards or allow horizontal scroll with a visible affordance.
- **Filters.** Show active filters as removable chips, provide "clear all", persist in the URL, show result counts, and never return a dead end: empty results suggest relaxing a filter.
- **States.** Skeletons shaped like final content, partial-failure per widget, last-updated time, and explicit empty states with the next step.
- **Density.** Dashboards use small type (mostly up to 24px for the largest number) and tight spacing, but keep contrast and 24px minimum targets.
- **Accessibility.** Give each chart a text summary and a data table alternative; do not rely on hover for essential values; support keyboard focus on data points when interactive.

## AI and conversational interfaces

- **Show the work in progress.** Stream responses, show a clear "thinking" or "working" state, and allow Stop at any time.
- **Set expectations.** Say what the assistant can and cannot do near the input; give 3-5 concrete example prompts for the empty state.
- **Make output editable and reversible.** Edit, regenerate, copy, undo; keep the user's original input.
- **Calibrate trust.** Cite sources, show uncertainty where relevant, and make verification one click away. Never present generated content as verified fact.
- **Confirm consequential actions.** Anything that sends, deletes, buys or publishes needs a preview and an explicit confirm.
- **Error and refusal states.** Explain plainly what happened and offer an alternative; never dead-end.
- **Respect control and privacy.** Show what data is used, allow clearing history, and avoid surprising memory or personalization.
- **Long-running tasks.** Show progress by named steps, allow leaving and returning, and notify on completion.
- **Accessibility.** Announce streamed content politely (`aria-live="polite"`, throttled), keep the input reachable, and preserve scroll position when new content arrives unless the user is at the bottom.
