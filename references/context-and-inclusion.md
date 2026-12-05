# Context, culture and inclusion

There is no one-size-fits-all design. Ask whose perspective you are taking, and whether it is the only one.

## 1. Know the audience context

Before choosing density, color, language and flow, answer:
- **Device and network**: mobile-first or mobile-only? Entry-level phones, small screens, slow or metered data, intermittent connectivity?
- **Literacy and language**: reading level, scripts, multiple languages, mixed-language users, voice use?
- **Culture**: color meanings, imagery, names, address and date formats, religious and regional norms, payment habits.
- **Digital familiarity**: first-time internet users vs power users; assisted use (a relative or agent operates the app).
- **Stakes and trust**: money, health, identity, government services.
- **Competition and expectation**: what familiar sites/apps do users already know?

State your answers as assumptions in the intent brief.

## 2. Information density is cultural and contextual

- In high-context cultures (many South and East Asian markets), users often prefer rich, dense pages with much information up front, and perceive complex layouts as less complex than low-context audiences do. Do not assume minimalism is universally better.
- Dense is not disorganized: use clear grouping, hierarchy, visible sections and consistent patterns so a lot of content stays scannable.
- Progressive disclosure is a tool, not a rule: sometimes users prefer to see everything at once; test both.
- Familiarity can outweigh modernization: a long-standing public or banking service may work better unchanged because people already know where things are. Changing a layout used by many people costs adaptation time; change deliberately, with transitions and communication.
- Start with what matters most: if most visitors come to see the menu, price list or status, put it first and defer promotions.

## 3. Low bandwidth, low-end devices, offline

- Performance is accessibility: small bundles, compressed images (AVIF/WebP), lazy loading, system fonts or subsetted web fonts, minimal third-party scripts, server-rendered content.
- Show something useful quickly; skeletons and cached content; avoid blocking on large hero videos; provide static posters; respect data-saver preferences.
- Offline-first where connectivity is unreliable: queue actions, sync later, show sync state.
- Track load time and response time as product KPIs; test on throttled networks and mid-range hardware.
- Light-weight alternatives: text-first fallback, no autoplay video, optional high-quality media.

## 4. Language, scripts and localization

- **Multilingual support**: design for translation from the start; language switcher visible and persistent; remember choice; use language names in their own script.
- **Fonts**: choose families with broad script coverage; verify rendering of every supported script.
- **Typography rules change by script**: do not apply negative letter-spacing to connected or complex scripts; increase line-height for scripts with tall marks (e.g. 1.6-1.8 for many Indic scripts); avoid italic and all-caps where they do not exist; avoid mixing script sizes carelessly; test truncation (`text-overflow`) with real strings.
- **Text expansion**: translated strings can be 30-200% longer; no fixed-width buttons or labels; avoid concatenating strings.
- **Right-to-left**: use logical CSS properties (`margin-inline`, `padding-block`, `inset-inline`), mirror layouts and directional icons, keep numbers and media controls correct.
- **Formats**: use locale-aware date, time, number, currency and plural formats via `Intl`; support local calendars and numerals when needed; accept varied phone number formats; allow single-name or long names; address forms that fit the country; flexible honorifics.
- **Plain language**: short sentences, everyday words, no jargon; instructions that can be understood by a first-time user; localized onboarding and walkthroughs; examples relevant to the user's life.

## 5. Low literacy and assisted use

- Icon + label together; large, clear targets; one task per screen; step indicators; audio or voice guidance and voice input where valuable; imagery that explains.
- Avoid text-only error messages; pair with an illustration or icon and a clear action.
- Offer help in several channels (phone, chat, in-person assist); allow a trusted person to help (assisted mode) without compromising privacy.
- Allow exploration without mandatory login (guest mode, previews); delay account creation until necessary.

## 6. Color and imagery across cultures

- Colors carry different meanings by region, religion and occasion (white as purity or mourning, red as luck or danger, bright colors at celebrations or at funerals in some places). Research your market; avoid gradients and palettes copied from other cultures without checking.
- Use imagery of people the audience recognizes; avoid stereotypes; show diversity in age, gender, ability and region.
- Symbols and gestures (thumbs-up, owls, hand signs, check/cross marks) vary in meaning.

## 7. Accessibility baseline (non-negotiable)

- Target **WCAG 2.2 AA** at minimum; test early and often with automated tools, manual checks, screen readers, voice control and, where possible, users with disabilities.
- Keyboard operability, visible focus, sufficient contrast, text resize to 200%, no reliance on color alone, target size at least 24 px (44 px recommended on touch), captions and transcripts for media, no flashing, reduced-motion support, clear error identification and recovery, consistent navigation, accessible authentication (no cognitive tests as the only option).
- Offer an accessibility statement and a feedback route; fix issues found before public launch.
- Inclusive design improves usability for everyone (temporary and situational limitations, glare, one hand, noise).

## 8. Trust for sensitive services

- Show clear ownership and contact information, privacy and data-use transparency with explicit consent, secure hosting indicators, minimal external links in apps, and consistent branding at every step.
- Prevent errors: validate, confirm, offer recovery; split long forms into sections with help at each step and save-and-resume.
- Support national or common sign-in options where relevant, with explicit consent screens.
- Avoid dark patterns especially with vulnerable users: assume lower familiarity with scams, so make real things recognizable and fake things hard to imitate.

## 9. Design for the full journey

Experience design is more than the screen: consider access to devices, shared phones, data cost, support channels, offline steps (paper forms, OTP by voice), delivery, and follow-up. Main quest: the interface. Side quests: understanding users and culture. Both are required.
