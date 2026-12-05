# Product patterns: genres, landing pages, onboarding, retention

## 1. App design genres

Every premium app picks a genre and commits. An app with no genre looks like the average of all apps (gradients, emojis, stat cards, generic white space).

| Genre | For | Rules | How to stand out |
|---|---|---|---|
| **Quiet** | productivity, planners, finance, travel tools | neutral background, one accent color, type does the work, no decoration, big numbers, small labels, lots of space | stay calm everywhere, add one signature moment people want to screenshot (a live-activity takeover, a colorful day timeline) |
| **Character** | wellness, habits, learning, companions, kids | a character with real emotions, rounded shapes, bold owned colors, big celebrations | give the character a job and a story; if you delete it the app should stop working (it grows, reacts to streaks, is the conversation) |
| **Atmosphere** | sleep, meditation, focus, mood | full-screen imagery or 3D, dark or soft colors, slow motion, very little text, sound as part of design | own one material or object everywhere (home, score, ads) |
| **Data** | fitness, health, sleep, money tracking | one hero number per screen, color means something (green good, red warning), rings and gauges instead of tables, numbers that animate | do not just show the number, say what it means in plain language ("You slept badly. Take it easy today.") |
| **Loud** | social, events, dating, creators | huge expressive type, user content as the design, themes and effects users can pick and share | let people make it theirs; the layout underneath stays strict, only the skin is loud |

Trend notes:
- Trackers evolved from dashboards to a caring-for-a-pet loop. Logging is a chore; looking after something that needs you is not.
- A growing class of apps lives where users already are: widgets, lock screen, live activities, Dynamic Island, notifications. There, you get about 2 seconds and a few centimeters: one number, one action, readable at a glance. Design the widget first, the notification second, the app last.
- Notifications are screens. Bad: "Don't forget to log today." Good: specific, well-timed, human, tied to a feeling or event.

What every premium app shares:
- one job per screen, one system, one font family, one icon set, one spacing scale
- motion that settles like real objects
- copy that sounds like a person
- designed moments AI-generated UIs skip: empty screen, error, win, blocked state ("You set this rule yesterday. Past you was right." instead of "Access denied")

## 2. Useful over pretty (app-building rules)

1. **Core first.** Build the working core before polishing screens. If people will not use the ugly version, they will not use the pretty one.
2. **Audit decoration.** For every custom illustration, transition and animation ask what it does for the user. Keep it if it helps comprehension; otherwise keep it knowingly as craft, not for users.
3. **Keep only one thing unique.** Use native components for navigation, tab bars, back buttons, settings. Spend craft on the screen that defines the product (camera screen for a camera app, trading flow for a trading app).
4. **Highlight one thing at a time.** Decide what is loudest and tone down the rest. More than two highlights on a screen means you have not decided.
5. **Trust numbers.** Pick one metric (signups, retention, flow conversion), test variants.
6. **Watch five real people.** Hand over the phone, say nothing, do not help, do not ask them to explain; watch hesitation. Fix and repeat until nobody gets stuck.
7. **Make many bad designs.** Explore 10 rough directions, narrow to 3, pick 1. Practice with one screen per day under a time limit.

## 3. Landing page and website structure

Typical high-performing flow:
1. **Hero**: one actionable headline that promises what the product does; short subtext; primary CTA (and optional secondary); strong visual that relates to the audience; proof stats.
2. **Logo ribbon / immediate proof** (rotating or static).
3. **How it works** (large visuals, not tiny step icons).
4. **Features**: tabs, bento grid or alternating rows; large images, minimal text (cut most of the copy).
5. **Social proof**: testimonials from people like the visitor, placed close to CTAs; less blocky than a wall of quotes.
6. **Pricing** (if relevant): arranged on purpose, recommended plan highlighted, honest about who each plan is for.
7. **Final CTA**: heavy bold type, image or brand background, left-aligned or centered, one action.
8. **Footer**: real navigation and legal links.

Hero checklist:
- Nav is small and quiet; most prominent item is the member/login or primary action.
- Text block does not dominate; spacing is intentional; headline short.
- Image focal point not covered; background not busy; text readable.
- Stats below use contrast via opacity rather than extra sizes.
- Above-the-fold image prioritized for load; explicit dimensions.

"Frankenstein" method for original layouts:
1. Collect sections you like from 4-6 sites (hero from one, logo ribbon from another, features from a third, testimonials from a fourth, CTA from a fifth).
2. Adjust each to the new brand: change imagery to the audience, cut text, enlarge visuals.
3. Strip it to a wireframe, discard the sources.
4. Apply your identity: background, noise, type, accents, icons, imagery.
5. The same wireframe can carry different identities, producing entirely different feelings.

Make sites feel alive, not soulless:
- Show the audience (restaurant items for restaurant software; laptops and keyboards for freelancers).
- Real images, specific language, a distinct visual identity.
- Avoid the "vibe-coded" look: no images, generic copy, monospace fonts, identical cards.

## 4. Onboarding and flows (UX example)

Typical SaaS onboarding:
1. Name + email (with escape hatch to login).
2. Verify email by link/code. Decide: block until verified, or allow continuing with a gentle reminder. Either can be right; choose deliberately.
3. Create workspace; ask team size.
4. **Branch**: team path (invite teammates) vs individual path (skip invite, solo setup).
5. Land in a useful first state with the core action visible.

Design principles for flows:
- Every screen has one primary action and a way back.
- Ask only what shapes later steps; defer the rest.
- Branch early, then each branch gets its own tailored screens (invite-your-team page for managers; set-up page for solo users).
- Show progress; use sensible defaults; keep forms short with proper autocomplete.

## 5. Engagement and retention framework (use ethically)

Six steps from open to habit:

1. **The Itch (trigger).** External triggers (notifications, badges) start the habit, but internal triggers (boredom, curiosity, feeling behind) sustain it. Write down the feeling your app answers; craft notifications that speak to that feeling, not "we miss you".
2. **The Lazy Thumb (ease).** Motivation fluctuates; ease you can control. Identify the core action, count the steps, cut to one. Make its button the largest thing on screen, at the bottom within reach. Lower the bar for what counts as done (a streak that counts one lesson, not a full goal).
3. **The Paved Path (defaults).** People take what is preselected. Show the one thing that matters on open; give every decision a good default; avoid menus-first home screens.
4. **The Slot Machine (variable reward).** Predictable rewards fade (the tenth badge means nothing). Vary timing and size of rewards so users cannot predict them, but deliver often enough to feel worthwhile.
5. **The Bottomless Pit (no dead ends).** List every dead end: end of list, empty search, finished lesson, error state. Make each lead somewhere useful (related results, next lesson, what's next). 
6. **The Piggy Bank (investment).** Each use should leave something behind: preferences, history, playlists, progress, connections, personalization. Ask: if the user uninstalled today, would they lose anything?

Ethics: apply these to help people accomplish what they came for. Do not remove stopping cues for products that harm time or wellbeing, do not exploit compulsion for vulnerable audiences, always offer clear exits and respect user control. Prefer streaks that forgive, rewards that matter, and notifications that are honest and useful.

## 6. Copy and microcopy

- Headline: one promise, concrete, in plain language.
- Buttons: verb + object ("Save changes", "Book a table"), not "Submit".
- Empty states: explain and offer the next step, with personality matching the genre.
- Errors: say what happened and how to fix it; never blame the user.
- Notifications: specific, timely, human.
- Sound like a person; avoid corporate speak.

## 7. Search and discovery UX example (travel/booking)

- Start from the user's intent: search. A search bar with destination, travelers, dates is the minimum viable design.
- Add intent #2 (browse): show listings. Add intent #3 (refine): filters.
- Listing cards: image, location, rating, price first; short descriptions only; detail view for the rest.
- Handle long names and bright images (truncate; circle behind icons).
- Prefer "Load more" to infinite scroll so footer and control remain reachable.
- Fonts, colors and icons change aesthetics; only new intents change functionality.
