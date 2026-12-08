# Icons, symbols and type

Icons are symbolic communication: a shared visual cue that expresses an action or meaning faster than words. Type carries tone before anyone reads a word. Both must be consistent, clean and accessible.

## 1. Icon system

**Default set: Material Symbols** (Google Fonts, free, open, one family with weight/fill/grade/optical-size axes). Any single consistent set is fine if the project already has one (obey the project). Never mix sets, stroke weights or fills; never use emoji as icons.

Loading options (pick one, in this order of preference):
1. **Inline SVG** of only the icons used (best performance, no font dependency; copy path data from the set).
2. **Self-hosted subset** variable font with only needed glyphs (`icon_names=` subsetting on Google Fonts, or a local subset).
3. **Stylesheet link** (fast to start, heavier): `https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,300..500,0..1,0` with `font-display: block` risk handled by hiding until loaded.

Use rules:
- One style (Outlined, Rounded or Sharp) and one weight for the whole product; filled icons only for the active/selected state.
- Size matches the text line: 20px beside 14-16px text, 24px standalone, 16-18px inside dense tables. Optically align to the text baseline (`vertical-align: -0.125em` or flex centering).
- Color inherits text (`currentColor`); semantic color only for status, always with text.
- Decorative icon next to text: `aria-hidden="true"`. Icon-only control: accessible name (`aria-label`) plus tooltip, and a target of at least 44px (24px minimum).
- Icon + label together when meaning is not universal. Icon-only only for the universal set below.
- Never rely on an icon alone for destructive or financial actions.

### Where the usual icons go (use these conventions)

| Place | Icon (Material Symbols name) | Notes |
|---|---|---|
| Search field, leading | `search` | clear button `close` trailing when filled |
| Code/command/snippet block, top-right | `content_copy` -> `check` on success | auto-add (section 3) |
| Copyable value (API key, URL, ID) | `content_copy` | trailing inside the field |
| Password field, trailing toggle | `visibility` / `visibility_off` | label changes with state |
| Navigation menu (mobile) | `menu` | bottom/thumb zone when primary |
| Close / dismiss (dialog, toast, chip) | `close` | top-right, named "Close" |
| Back | `arrow_back` | top-left; chevron on iOS-style |
| Forward / next / "learn more" | `arrow_forward` | trailing the label |
| Dropdown / expand | `expand_more` / `expand_less` | rotates, with `aria-expanded` |
| Overflow menu | `more_horiz` (row) / `more_vert` (card) | named "More actions" |
| Add / create | `add` | label "New ..." beside it |
| Edit | `edit` | |
| Delete | `delete` | danger color, confirm or undo |
| Download / upload / share | `download` / `upload` / `share` | |
| External link | `open_in_new` | trailing, with "opens in new tab" in the name |
| Settings | `settings` | |
| Profile / account | `account_circle` / `person` | |
| Notifications | `notifications` | unread dot, not number only |
| Help | `help` | tooltip + link to docs |
| Info / success / warning / error | `info` / `check_circle` / `warning` / `error` | banners, toasts, field errors |
| Filter / sort | `filter_list` / `sort` | |
| Home / dashboard | `home` / `dashboard` | nav |
| Calendar / time | `calendar_today` / `schedule` | date pickers |
| Loading | spinner element, not an icon glyph | `aria-busy` |
| Theme toggle | `light_mode` / `dark_mode` | |
| Language | `language` | switcher |
| Mail / phone / location | `mail` / `call` / `location_on` | contact blocks |
| Star / favorite | `star` / `favorite` | filled when on |
| Drag handle | `drag_indicator` | with keyboard alternative |
| Copied feedback | `check` for 1.5-2 s, announce "Copied" | polite live region |

Place leading icons in inputs and list rows, trailing icons for actions and chevrons. Keep a consistent icon column so labels align.

## 2. Symbolic meaning (use the shared language)

- A symbol works when the audience already knows it (magnifier = search, arrow = continue, play triangle = media). Prefer the obvious; invent only for a brand mark.
- Shape psychology also applies to UI: circles friendly and inclusive, squares and rectangles stable and trustworthy, triangles directional and energetic, hexagons connected and technical, organic curves natural and calm, angular shapes sharp and strong. Rounded corners soften and make a product feel approachable; sharp corners feel formal. Match shape language to the brand's emotion and keep corner radius consistent.
- Symbols and gestures change meaning across cultures (thumbs-up, owls, check and cross); check the audience.

## 3. Copy buttons and other automatic helpers

Anything the user is meant to copy gets a one-click copy control automatically:
- Code blocks, terminal commands, install lines, API keys, URLs, IDs, webhook secrets, invite links, share links, error codes for support.
- Button top-right inside the block, always visible on touch, visible on hover/focus on desktop, 32-44px target.
- On success: swap the icon to `check`, change the label to "Copied" for about 1.5 seconds, announce through a polite live region, and fall back to selecting the text if the clipboard API fails.
- Multi-line command blocks copy without prompt characters (`$`) and without line numbers.
- Include `assets/enhance.js` (progressive enhancement, no dependencies): it adds the button to every `pre` block and every `[data-copy]` element automatically.
- Related automatic helpers: "show/hide" on secrets, "regenerate" with confirmation, `autocomplete` and `inputmode` on fields, paste-friendly OTP inputs, a clear (`close`) button on search, a character counter near limits, and a "Back to top" only on very long pages.

## 4. Fonts: good, clean, readable

Rules:
- **One family is usually enough; two at most** (e.g. clean sans for UI, plus a serif or mono for a distinct job). Build hierarchy with size, weight and color, not more families.
- Prefer **variable fonts** (one file, many weights), `font-display: swap`, subset to the scripts you serve, preload the one or two critical files, and set a metric-matched fallback to avoid layout shift.
- Body 16px minimum, line-height 1.5 (Indic and other tall scripts 1.6-1.8), line length 60-80 characters, no negative letter-spacing on small text or connected scripts, slight negative (-1% to -3%) only on large Latin headings.
- Numbers in tables, prices and metrics: `font-variant-numeric: tabular-nums`.
- Sentence case beats ALL CAPS for readability; use caps with +4-8% tracking only for tiny labels.
- Avoid thin weights (<300) and decorative display fonts for body; avoid more than 3 weights in use.

Clean, well-supported choices (open licenses; verify license for your use):

| Role | Good options | Feel |
|---|---|---|
| UI sans, neutral | Inter, Geist, Source Sans 3, IBM Plex Sans, Noto Sans | clean, product, readable |
| UI sans, friendlier | DM Sans, Plus Jakarta Sans, Manrope, Nunito Sans, Figtree | warm, modern |
| Geometric / futuristic | Outfit, Sora, Space Grotesk, Lexend | tech, bold |
| Serif for personality | Source Serif 4, Newsreader, Fraunces, Lora, Merriweather | editorial, trust, premium |
| Monospace for code | JetBrains Mono, IBM Plex Mono, Geist Mono, Fira Code | commands, IDs, keys |
| Indic scripts | Noto Sans Devanagari / Bengali / Tamil / Telugu etc., Hind, Mukta | pair with a Latin sans of similar x-height |
| Arabic / Hebrew | Noto Sans Arabic, IBM Plex Sans Arabic, Heebo | RTL tested |
| CJK | Noto Sans CJK, system CJK fonts | do not ship full CJK web fonts to slow networks |

System stack fallback (zero download, fast and clean):
```css
font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif;
font-family: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;
```

Choose type from the brand's emotion (symbolic meaning): a modern clean sans for technology and speed, a serif for heritage and trust, a rounded sans for friendly consumer products, a mono accent for developer tools. A playful face on a serious product, or the reverse, sends the wrong message.

Define roles once as tokens: `--font-ui`, `--font-display`, `--font-mono`, and a type scale (`--text-xs` to `--text-4xl`).
