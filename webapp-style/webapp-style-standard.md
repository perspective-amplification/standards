# Web app style standard

How Perspective Amplification web apps (Tonestack, Schematic, Valve Designer, the valve tester software and whatever follows) should look and behave, so that they read as one family and as the website's relatives.

Everything here is implemented in `pa-tokens.css`, in this folder. `specimen.html` shows it all working in light and dark. Copy `pa-tokens.css` into the app (or import it from its build) and use the CSS variables; do not copy hex values into app code. If something is missing, add it to the tokens file here first, then update each app's copy. Record the standard's commit in the app's `docs/third-party.md` or README so drift is visible.

## 1. Principles

1. **Ink and paper.** Dark ink chrome (header, footer, toolbars) around a warm paper body, exactly as on the website. Content sits on white cards.
2. **One accent.** Amber is the dot at the centre of the vortex mark, and it is used about as sparingly. It marks the current thing: the active tab, the focus ring, the selected item, the primary button on hover.
3. **Flat and bordered.** No shadows, no gradients. Structure comes from 1px rules, radius and the card's heavy top edge.
4. **Plain and technical.** The reader can read a schematic. Show values, units and results; explain design decisions, not fundamentals.
5. **Desktop first, sane on a phone.** These replace desktop apps, so a side panel plus workspace is the norm, but the layout must collapse to a single column under 768px.

## 2. Colour

| Token | Hex | Use |
|---|---|---|
| `--pa-ink` | `#17141F` | App bar, footer, primary button, text on light |
| `--pa-ink-raised` | `#241F30` | Menus and panels on ink; dark-theme cards |
| `--pa-cream` | `#EDE8DC` | Text on ink |
| `--pa-amber` | `#FF9E2C` | Accent: active/selected/focus, fills and indicators |
| `--pa-paper` | `#F7F5F0` | Page and app background |
| `--pa-card` | `#FFFFFF` | Cards, side panels, schematic and plot canvases |
| `--pa-rule` | `#DEDAD0` | Borders and dividers |
| `--pa-text-muted` | `#5E5868` | Secondary text, labels |
| `--pa-link` | `#A64D00` | Text links on light backgrounds |
| `--pa-ok` / `--pa-error` | `#2F7D4F` / `#B3261E` | Status (lighter variants in the dark theme) |

Rules:

- **Amber is never text on a light background.** It is only 1.9:1 on paper. Use `--pa-link` (5.2:1) for links, or put amber behind ink text (8.8:1). On ink, amber text is fine (8.8:1).
- Colour never carries meaning alone. Status uses an icon or a word as well.
- Schematics, plots and PCB views are always drawn on **white**, in both themes, as on the website, where the white SVGs standing out against the beige is a deliberate look.

## 3. Typography

- **UI and body:** Inter (OFL). Weights 400, 600, 700. Headings 700, tight (`-0.01em`).
- **Values, readouts, code:** JetBrains Mono (OFL), tabular numerals, right-aligned in tables and numeric fields (`.pa-value`, `td.num`).
- **Schematic labels:** Patrick Hand (OFL), in drawings only, never in UI.
- **Overlines:** small, 0.22em letter-spacing, uppercase, regular weight. This echoes AMPLIFICATION under the wordmark in the lockup.
- Self-host the fonts as woff2 from the app's own origin. No Google Fonts or other third-party requests: the site is UK-based, the apps should work offline, and everything stays redistributable like the rest of the open-source work.

Scale: 12, 14, 16, 20, 28, 36px (`--pa-text-xs` to `--pa-text-2xl`). Body is 16px, line-height 1.5.

> **Check:** Inter is my match for the lockup typeface, not a confirmed one. If the wordmark uses something else, change `--pa-font-ui` in one place.

## 4. Layout and shape

- Spacing is a 4px scale (`--pa-1` to `--pa-12`). Use 16px inside panels, 24px between cards.
- **Cards:** white, 1px rule, 12px radius, 20px padding, **5px ink top edge** (amber in the dark theme). This is the website's `pa-card`, so keep it identical. Cards stack full width with 24px between them.
- **Controls:** 8px radius, minimum 40px high.
- **Images and canvases:** 8px radius.
- **App shell:** a 56px ink app bar (mark, app name, navigation, theme toggle), a 300px side panel for parameters, and a workspace. Under 768px the panel moves above the workspace.
- Keep the home-page habit of **no Home link**: the mark in the app bar is the way back.
- Footer matches the site: Blog, GitHub, Contact Us, Licences, Cookie Policy where they apply.

## 5. Brand assets

The master files are in `assets/logo/` in the website repo (`specimen.html` here carries a copy of `mark-on-dark.svg` so that it works on its own):

| Where | File |
|---|---|
| App bar (on ink) | `mark-on-dark.svg`, 32px high, next to the app name in text |
| Light page headers, about boxes | `lockup-on-light.svg` |
| Dark splash or about box | `lockup-on-dark.svg` |
| Favicon | `favicon.svg` and `favicon.ico` |
| Installed or desktop icon | `app-icon.svg`, `app-icon-1024.png`, `app.ico`, `app.icns` |

Leave clear space equal to the amber dot's diameter around the mark. Do not recolour it (ink, cream or black/white variants only; the amber dot stays amber except in the black and white versions) and do not stretch it.

## 6. Components

All in `pa-tokens.css`; the specimen shows each one.

- **Buttons:** one primary (`pa-btn--primary`, ink fill) per view, then default (outlined), quiet and danger. Labels are verbs: Calculate, Export, Delete design. Primary gets an amber underline on hover.
- **Fields:** label above, hint below, error below in `--pa-error` with `aria-invalid`. Numeric and component-value fields use the mono face, right-aligned.
- **Tabs:** the same pattern as the design pages (amber underline for the selected tab). Use them to stop users landing on a wall of schematics and maths.
- **Tables:** parts lists and controls tables; muted uppercase headers, numbers right-aligned.
- **Notes:** left-edge colour plus an icon: ink (info), green (ok), amber (warning), red (error).
- **Focus:** 3px amber outline, 2px offset, on every interactive element. Never remove it.

## 7. Content and domain conventions

- UK English. First person where the app speaks ("I"); otherwise plain and direct. Dry humour is welcome in small doses (empty states, About), never in errors.
- The output level control is **Volume**, never Level or Output.
- Component values are written as on the schematics: `22n`, `100n`, `22u`, `1M`, `4k7`. Show the unit once it is not obvious (`9 V`, `129 Hz`), with a space before the unit.
- Give a result and why it matters (corner frequency and what it does), not just the number.
- Never invent values. If an app shows a derived or assumed number, say where it came from.
- The Hitchhiker's references stay oblique.

## 8. Accessibility

- Text contrast at least 4.5:1, UI and focus indicators at least 3:1. The token pairs above have been checked.
- Everything works from the keyboard. Target size at least 40px.
- Respect `prefers-reduced-motion` (the tokens only add 120ms colour transitions, and only when motion is allowed).
- Theme: `data-theme="light"` (default), `"dark"`, or `"auto"` to follow the system. Persist the user's choice.
- Schematic and plot images need alt text or a text equivalent (a parts list or table).

## 9. Licensing and housekeeping

- Apps are GPL-3.0-or-later; symbol and artwork libraries are CC0; fonts are OFL. Put the licence and a repository link in the About box and footer.
- Each web app's `AGENTS.md` links to this standard and says to use `pa-tokens.css` rather than inventing styles (see the [software standard](../software-repo-standard.md)).
- Fonts must be redistributable (OFL or similar) and are self-hosted, in line with the software standard.

## 10. Checklist for a new app

- [ ] Links `pa-tokens.css`; no hard-coded colours or fonts
- [ ] Ink app bar with the mark and app name
- [ ] One primary button per view
- [ ] Cards have the ink top edge
- [ ] Schematics and plots on white
- [ ] Works at 390px and in the dark theme
- [ ] Focus visible, keyboard works
- [ ] Values in mono, `n/u/k/M` notation, Volume not Level
- [ ] Licence and repo link in the footer
