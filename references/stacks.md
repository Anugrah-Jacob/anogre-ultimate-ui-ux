# Stack adapters: use this skill with any tech stack

The design rules are stack-independent. Only the *expression* changes. Always: (1) detect the stack, (2) obey the project's existing conventions and component library, (3) translate tokens into the stack's native idiom, (4) use native accessibility primitives.

## 1. Detect first (run `python3 scripts/route.py --detect .`)

| Signal | Stack |
|---|---|
| `package.json` deps: react, next, remix, vite | React / Next / Remix |
| vue, nuxt | Vue / Nuxt |
| svelte, @sveltejs/kit | Svelte / SvelteKit |
| @angular/core | Angular |
| astro | Astro |
| solid-js, qwik, lit | Solid, Qwik, Lit |
| tailwindcss, `tailwind.config.*`, `@theme` in CSS | Tailwind |
| `components.json`, @radix-ui/*, @headlessui/*, @mui/*, chakra, antd | component libraries |
| `pubspec.yaml` | Flutter |
| `*.xcodeproj`, `Package.swift` | SwiftUI / UIKit |
| `build.gradle*` with compose | Jetpack Compose |
| `react-native`, `expo` in package.json | React Native |
| `composer.json` (laravel), `Gemfile` (rails), `manage.py` (django), `*.blade.php`, `*.erb`, `*.html` templates | server-rendered |
| `electron`, `tauri` | desktop web shells |
| `.csproj` with WPF/WinUI/MAUI/Avalonia | .NET desktop/mobile |
| nothing | plain HTML/CSS/JS (default) |

If a design system or component library is already installed, **use its components and tokens**; extend, never fork or restyle from scratch.

## 2. Token translation

Define tokens once (see `assets/tokens.css`), then map:

| Concept | Web (CSS) | Tailwind v4 | Tailwind v3 | React Native | Flutter | SwiftUI | Compose |
|---|---|---|---|---|---|---|---|
| color | `--brand` | `@theme { --color-brand }` | `theme.extend.colors` | theme object | `ColorScheme` / `ThemeExtension` | Asset catalog color / `Color` extension | `MaterialTheme.colorScheme` |
| spacing | `--space-*` | `--spacing` scale | `theme.spacing` | constants | `EdgeInsets` consts | `CGFloat` constants | `Dp` constants |
| type | `--text-*` | `--text-*` | `fontSize` | `StyleSheet` / fonts | `TextTheme` | `Font` / Dynamic Type styles | `Typography` |
| radius | `--radius-*` | `--radius-*` | `borderRadius` | numbers | `BorderRadius` consts | `RoundedRectangle` | `Shapes` |
| dark mode | `light-dark()` / `prefers-color-scheme` | `dark:` variant | `dark:` | `useColorScheme` | `ThemeMode` | `colorScheme` environment | `isSystemInDarkTheme()` |
| motion | `--dur-*`, `--ease-*` | custom `transition` utilities | same | `Animated` / Reanimated config | `Duration`/`Curves` | `Animation` tokens | `tween`/`spring` specs |

Rule: no raw hex, magic spacing numbers or ad-hoc durations inside components; reference tokens.

## 3. Web frameworks

**Plain HTML/CSS/JS**: start from `assets/tokens.css` and `assets/components.css`; progressive enhancement; native elements first.

**React / Next / Remix**: component-per-pattern; keep interactive widgets in client components, static content on the server; use the framework's image and font optimizers (explicit sizes, priority for LCP); use primitive libraries (headless, Radix-style) for menus/dialogs/combobox accessibility; avoid state libraries for purely visual state (use CSS `:has`, `:focus-within`, `[data-state]`); use `useId` for label/description wiring; Suspense + skeletons for loading; avoid effects for derived layout; no `div onClick`.

**Vue / Nuxt**: SFC with scoped styles plus global tokens; `v-model` with native inputs; Teleport for overlays; `<Transition>` honors reduced motion by CSS; generate ids with `useId`.

**Svelte / SvelteKit**: use actions for focus trap/outside click only when native `dialog`/`popover` is not enough; transitions with `prefers-reduced-motion` guard; stores for theme.

**Angular**: use CDK a11y primitives (focus trap, live announcer, overlay); Material or project library tokens; `ngOnPush`-friendly state; reactive forms with accessible error messages.

**Astro and static sites**: ship zero JS by default; islands only for interactivity; image component with dimensions; view transitions with fallback.

**Tailwind**: define your palette and radius in the theme, **do not keep default indigo/violet**; encode states with variants (`hover:`, `focus-visible:`, `aria-[expanded=true]:`, `data-[state=open]:`, `motion-reduce:`); extract repeated class combos into components, not `@apply` sprawl; keep tokens in CSS variables so non-Tailwind code shares them.

**Component libraries (shadcn-style, MUI, Chakra, Ant, Bootstrap)**: customize through their theme layer first (tokens, variants), then wrapper components; never leave library defaults unchanged for brand-level screens (default look is a slop tell); verify keyboard and focus behavior is preserved after customization.

**Server-rendered (Laravel, Rails, Django, .NET)**: semantic templates with partials per component; progressive enhancement with the framework's lightweight JS (Hotwire/Livewire/HTMX/Alpine) for optimistic UI and partial updates; server-side validation messages rendered next to fields with the same markup as client-side errors; CSRF-safe forms; localization through the framework's i18n.

**Desktop web shells (Electron/Tauri)**: respect platform conventions (menu bar, window controls, shortcuts); no hover-only; high-DPI assets; native context menus where possible.

## 4. Mobile and native

**React Native / Expo**: `Pressable` with `accessibilityRole`, `accessibilityLabel`, `hitSlop` for 44 pt targets; `SafeAreaView`/insets; `KeyboardAvoidingView`; `useColorScheme`; `FlatList` virtualization; Reanimated for 60 fps motion with reduce-motion check (`AccessibilityInfo`); platform-specific back and navigation conventions.

**Flutter**: `ThemeData` + `ColorScheme.fromSeed` customized, `ThemeExtension` for custom tokens; `Semantics`; `MediaQuery.textScalerOf` for text scaling; `LayoutBuilder` for adaptive layouts; `SafeArea`; respect `MediaQuery.disableAnimations`.

**SwiftUI / UIKit**: semantic colors and asset catalog, Dynamic Type (`.font(.body)`), `accessibilityLabel/Hint/Traits`, 44 pt minimum, system components (tab bar, navigation stack, sheets) for conventions, `@Environment(\.accessibilityReduceMotion)`, haptics with `UIImpactFeedbackGenerator`, safe areas.

**Jetpack Compose**: `MaterialTheme` with custom `ColorScheme`/`Typography`/`Shapes`; `Modifier.semantics`; `minimumInteractiveComponentSize`; `WindowSizeClass` for adaptive layouts; `LocalReduceMotion` equivalents; edge-to-edge insets.

**.NET (WPF, WinUI, MAUI, Avalonia)**: resource dictionaries/styles as tokens, automation properties for accessibility, high-contrast theme support, DPI scaling.

**Games / 3D / WebGL**: HUD readable at distance, safe zones, controller and keyboard navigation, text scaling and colorblind modes, reduced motion/camera shake toggles; do not put essential UI inside the 3D scene without an accessible alternative.

## 5. Agent environments

The skill is plain Markdown plus Python 3 stdlib scripts, so it works in any agent:

| Environment | Entry |
|---|---|
| Skill-folder agents | install folder; `SKILL.md` loads on demand |
| `AGENTS.md`-reading agents | drop the single-file edition in the project root |
| IDE rules (Cursor, Copilot, Windsurf, etc.) | save the single-file edition as that tool's rules file |
| Chat-only | paste `SKILL.md` (core) and the references the task needs |
| Agents without a shell | skip scripts; apply the checklists manually |
| Agents with a browser or Playwright | run `scripts/uxtest.py` for rendered tests |

Never assume a framework: ask the repo, not your memory.
