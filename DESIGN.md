---
name: Harvey Phan
description: Harvey Phan's robotics and AI portfolio, printed in one cobalt ink on cream paper like an antique copperplate etching.
colors:
  ground: "#f7f2e7"
  paper: "#f2e9d5"
  paper-deep: "#ebe0c8"
  ink: "#1b2b50"
  muted: "#45557a"
  accent: "#24418c"
  accent-press: "#1c3473"
  border: "#d9cdb3"
typography:
  display:
    fontFamily: "Instrument Sans Variable, Instrument Sans, system-ui, sans-serif"
    fontSize: "calc((100vw - 2 * (12px + clamp(20px, 2.6vw, 40px))) * 0.1822)"
    fontWeight: 500
    lineHeight: 0.8
    letterSpacing: "-0.045em"
  headline:
    fontFamily: "Instrument Sans Variable, Instrument Sans, system-ui, sans-serif"
    fontSize: "clamp(2.25rem, 1.3rem + 3vw, 4.25rem)"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Instrument Sans Variable, Instrument Sans, system-ui, sans-serif"
    fontSize: "clamp(1.25rem, 1.1rem + 0.6vw, 1.625rem)"
    fontWeight: 400
    lineHeight: 1.35
    letterSpacing: "-0.012em"
  body:
    fontFamily: "Instrument Sans Variable, Instrument Sans, system-ui, sans-serif"
    fontSize: "clamp(1rem, 0.96rem + 0.2vw, 1.125rem)"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Instrument Sans Variable, Instrument Sans, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.5
rounded:
  md: "10px"
  lg: "16px"
  card: "28px"
  full: "999px"
spacing:
  edge: "12px"
  gut: "clamp(20px, 2.6vw, 40px)"
  margin: "calc(12px + clamp(20px, 2.6vw, 40px))"
  col-gap: "clamp(16px, 1.8vw, 28px)"
  section: "clamp(112px, 13vw, 208px)"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.ground}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
    padding: "0 22px"
    height: "46px"
  button-primary-hover:
    backgroundColor: "{colors.accent-press}"
  card:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
  pager-link:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "16px"
  pager-link-hover:
    backgroundColor: "{colors.paper-deep}"
  menu-sheet:
    backgroundColor: "{colors.paper-deep}"
    rounded: "{rounded.lg}"
    padding: "10px"
  menu-item:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "12px 14px"
  menu-item-hover:
    backgroundColor: "{colors.ground}"
---

# Design System: Harvey Phan

## Overview

**Creative North Star: "The Copperplate Print"**

The site is an antique topographical etching: cream paper, one cobalt ink, and engraved plates of Stanford and of each project. Everything a visitor reads or sees is printed in that ink. The hero is a paper card holding an etching of the Main Quad, a sentence and the one action set in its sky, and the name "Harvey Phan" engraved across the paper beneath it margin to margin, like the title line of a print. The footer returns the same composition with the Dish in the foothills and the name engraved again.

Density is wide and quiet: a 12-column grid inside one pair of outer margins, large section gaps, and plates scattered at their own widths and sides with empty paper around them. Depth is tone, never shadow: the page is the ground, cards and plates sit a step deeper on paper, the menu floats a step deeper still. Photographs are printed in the ink through a shared duotone filter so nothing on the page breaks the one-ink rule.

The site is light only. Print turns it into a clean black-on-white CV. The direction comes from Harvey's reference, an engraved cobalt-on-cream footer (2026-11-28); the dark night poster, elaya, launch film and open-design systems are retired and do not return.

**Key Characteristics:**
- Light only: one ground, one ink, one accent used on the action.
- One face, Instrument Sans, at five sizes; the name is the one display size, fitted margin to margin.
- AI-generated cobalt-on-cream copperplate etchings as the art: the Quad hero, the Dish footer, one plate per project.
- Cards are paper at a 28px radius; plates and photographs are square-cornered.
- Flat: no gradients, shadows, glass, pill badges, eyebrow labels, monospace, or hairline rules.

## Colors

Cream paper in three tones, one deep cobalt ink with a quieter muted step, and one brighter cobalt reserved for the action.

### Primary
- **Action Cobalt** (`accent`): the fill of the one action per group (Download resume, Resume, Back to the start), the focus outline, and the user's own waypoint ring on the hero lawn. Pressed and hovered it deepens to **Pressed Cobalt** (`accent-press`). Text on it is the ground colour.

### Neutral
- **Cream Ground** (`ground`): the page itself, text on the action fill, the menu item hover, and the selection text.
- **Plate Paper** (`paper`): every card (hero, write-up head, footer, pager links) and the well behind plates and photographs. Also the highlight end of the duotone filter.
- **Deep Paper** (`paper-deep`): one tone step down, for the floating menu sheet and the pager link hover.
- **Cobalt Ink** (`ink`): all text, the H mark, the G1's route and waypoint rings, the selection fill, and the shadow end of the duotone filter. The G1 sprite is recoloured to this ink.
- **Muted Ink** (`muted`): captions, dates, meta labels, the hero hint, footer link lists, and quote attributions.
- **Paper Edge** (`border`): the one edge colour, used only where a data table in a write-up needs row separation and in the command palette.

### Named Rules
**The One Ink Rule.** Everything on the page is printed in cobalt on cream. Photographs and the certificate go through the duotone filter (shadows Cobalt Ink, highlights Plate Paper); people photos may restore their colour on hover, nothing else may.

**The Action Rule.** Action Cobalt marks the action and the focus ring, not headings, links in text, or decoration. Text links stay in the ink and ink in an underline on hover.

**The Light Only Rule.** There is one theme. No dark theme, no toggle; only print flips to black on white.

## Typography

**Display Font:** Instrument Sans Variable (with Instrument Sans, system-ui, sans-serif)
**Body Font:** Instrument Sans Variable

**Character:** One open, slightly engraved-feeling grotesque carries everything. Hierarchy comes from size and a 400/500/600 weight step with negative tracking on the large sizes, never from a second family, italics, or capitals.

### Hierarchy
- **Display** (500, fitted to the measure, 0.8, -0.045em): the name "Harvey Phan" only, under the hero plate and in the footer. Its size is computed so the two words run from margin to margin on one line (two stacked lines on phones).
- **Headline** (500, `headline`, 1, -0.035em): section titles and the top heading of write-ups and the 404.
- **Title** (400 to 500, `title`, 1.35, -0.012em): the hero sentence, project titles, summaries, sub-heads in write-ups, the Specter quotes.
- **Body** (400, `body`, 1.55): running text, held to about 58 to 68ch.
- **Label** (400 to 600, 0.875rem, 1.5): dates, meta terms, captions, hints, button labels; Muted Ink when secondary. Figures take tabular numerals.

### Named Rules
**The Five Sizes Rule.** Text is set at five sizes: the fitted name, headline, title, body, label. A new surface picks one of them.

**The Monument Rule.** The name is the only display type. It is fitted margin to margin, never set at a fixed size, and appears under the hero plate and in the footer, nowhere else.

**The Upright Rule.** Nothing is italic and nothing is set in capitals; `cite` renders upright.

## Layout

One pair of outer margins: cards sit 12px (`edge`) from the viewport, and content inside them and on the page aligns to `margin` (`edge` plus a fluid `gut`). Content uses a 12-column grid with a fluid `col-gap`; sections are separated by `section`, and a section title sits 48 to 96px above its content.

The home work list is a scatter: plates alternate left (6 columns, 3:2), right (4 columns, 4:5, dropped to start below the left plate), and inset (7 columns, 16:9), with large row gaps. People are placed in staggered pairs. Write-ups open with a paper sheet split 42:58 (text left, plate filling the right), then a 3-column side rail against a 7-column text column. Everything collapses to one column at 860px; the hero's plate crops toward the tower and church and the sentence moves below it.

## Elevation & Depth

Flat. There are no shadows, no gradients, no blur. Depth is a tone step: Cream Ground, then Plate Paper for cards and plate wells, then Deep Paper for the floating menu sheet and hovered pager links. The hero etching fades into the paper by its own art, not by a gradient overlay.

**The Tone Step Rule.** To lift something, move it one paper tone deeper. Never add a shadow, border, or blur.

## Shapes

Two corner languages. Containers made of paper (the hero card, write-up head sheet, footer card, pager links) take a generous 28px radius (`card`). Plates and photographs are square-cornered, cut like printed plates, and clip their image. Actions (buttons, the search button, the skip link) are fully round; the menu sheet is 16px with 10px items inside it. The H mark is an ink square with rounded corners.

**The Plate Edge Rule.** A plate or photograph has square corners and no frame; only paper cards are rounded.

## Components

### Buttons
Solid, compact, cobalt.
- **Shape:** fully round (`full`), 46px minimum height (42px in the bar), 22px side padding, 10px gap to a 16px icon.
- **Primary:** Action Cobalt fill, Cream Ground label at the label size, weight 500.
- **Hover / Press:** deepens to Pressed Cobalt; presses to 0.97 scale.
- **Text link:** ink text, weight 500, 44px tall, with an arrow that leans forward on hover. Links inside text and lists ink in a 1.5px underline on hover.

### Cards / Containers
- **Corner Style:** 28px.
- **Background:** Plate Paper; Deep Paper on hover for pager links.
- **Shadow Strategy:** none (see Elevation & Depth).
- **Border:** none.
- **Internal Padding:** `gut` on the hero, sheet, and footer; 16px on pager links.

### Navigation
A plain bar: the H mark, four section links with ink-in underlines, a round search button, and the Resume button. On the home page it rides inside the hero card over the plate's sky. Under 860px the links and search hide and a Menu disclosure opens a Deep Paper sheet that floats on its tone step and fades in.

### Plates
Square-cornered etchings on a Plate Paper well, linked to their write-up. On hover the plate scales slowly (to about 1.035 over 1.1s).

### The Walking G1 (signature)
On the hero lawn the G1 sprite walks HARP's waypoint model (`src/lib/route-model.ts`) along a dotted ink route between three faint ink rings; the next ring brightens. Click or tap the lawn to give it a new waypoint, marked by an Action Cobalt ring that drops in. Under reduced motion it jumps to the waypoint instead of walking.

### Motion
One weighted ease (`cubic-bezier(0.22, 1, 0.36, 1)`). On load the name rises line by line through a mask and the hero sentence follows; sections rise 24px and fade in once, their parts staggered 80ms; plates scale slowly on hover; pages cross-fade by view transition. Reduced motion drops all travel and the view transition.

## Do's and Don'ts

### Do:
- **Do** print every photograph and document scan in the ink through the duotone filter.
- **Do** keep Action Cobalt for the action and the focus ring; one primary button per group.
- **Do** set text at the five sizes only, and fit the name margin to margin.
- **Do** put paper cards at 28px and leave plates and photographs square.
- **Do** lift with a paper tone step.
- **Do** drop travel under reduced motion.

### Don't:
- **Don't** add gradients, shadows, glass or blur, pill badges, eyebrow or kicker labels, monospace, or hairline rules.
- **Don't** add a second typeface, italics, or capitals.
- **Don't** add a dark theme or a theme toggle.
- **Don't** bring back the night poster, elaya, launch film, or open-design systems.

## Decisions

- 2026-11-28: direction taken from Harvey's reference, an engraved cobalt-on-cream footer. Light only, cream paper and cobalt ink.
- 2026-11-28: the dark night poster, elaya (Geist, black, gold), launch film, and open-design systems are retired.
