---
name: Harvey Phan
description: Harvey Phan's robotics and AI portfolio, cobalt ink and a touch of clay on cream paper, with etchings of Stanford and real figures from the work.
colors:
  ground: "#f7f2e7"
  paper: "#f2e9d5"
  paper-deep: "#ebe0c8"
  ink: "#1b2b50"
  muted: "#45557a"
  accent: "#24418c"
  accent-press: "#1c3473"
  clay: "#a4492a"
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
  figure: "8px"
  lg: "16px"
  card: "28px"
  full: "999px"
spacing:
  edge: "12px"
  gut: "clamp(20px, 2.6vw, 40px)"
  margin: "calc(12px + clamp(20px, 2.6vw, 40px))"
  col-gap: "clamp(16px, 1.8vw, 28px)"
  section: "clamp(88px, 9vw, 144px)"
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

The site is set like a fine print: cream paper, cobalt ink, a second ink of clay for numbers, an engraved etching of Stanford in the hero and the footer, and real figures from each project. The page is one continuous ground with no card seams (Harvey, 2026-11-28: "gaps in the palette"): the hero is the page itself, an etching of the Main Quad fading straight into the ground, a sentence and the one action set in its sky, and the name "Harvey Phan" engraved across the paper beneath it margin to margin, like the title line of a print. The footer returns the same composition with the Dish in the foothills and the name engraved again.

Density is calm and regular (Harvey, 2026-11-28: "too much blank space", "simple, elegant, professional"): a 12-column grid inside one pair of outer margins, sections that open under a fine rule with the heading left and a Specter line right, and content set in plain rows and grids. The etchings are Stanford's landscape (the hero, the strips between sections, the footer), never the work; every project shows a real figure from its own work (a run, a diagram, a chart, a screen) laid on a paper panel. Depth is tone, never shadow. Photographs keep their own colour.

The site is light only. Print turns it into a clean black-on-white CV. The direction comes from Harvey's reference, an engraved cobalt-on-cream footer (2026-11-28); the dark night poster, elaya, launch film and open-design systems are retired and do not return.

**Key Characteristics:**
- Light only: one ground, one ink, one accent used on the action.
- One face, Instrument Sans, at five sizes; the name is the one display size, fitted margin to margin.
- AI-generated cobalt-on-cream etchings of Stanford: the Quad hero, three landscape strips between sections, and the Dish footer; real figures for the projects; photographs in their own colour.
- A second ink, Clay, for measured numbers and the marks of current work.
- Small, quiet details: fine rules under section openings and between record rows, stack tags, a dotted Experience timeline.
- Flat: no gradients, shadows, glass, eyebrow labels, or monospace.

## Colors

Cream paper in three tones, one deep cobalt ink with a quieter muted step, and one brighter cobalt reserved for the action.

### Primary
- **Clay** (`clay`): the second ink, a fired terracotta. Measured numbers (the result on each card, the big stat on a write-up, the years in the record), the dot before current work and on current Experience roles, and the visitor's own waypoint ring on the hero lawn. Never a fill, never a heading.
- **Action Cobalt** (`accent`): the fill of the one action per group (Download resume, Resume, Back to the start), the focus outline, and the user's own waypoint ring on the hero lawn. Pressed and hovered it deepens to **Pressed Cobalt** (`accent-press`). Text on it is the ground colour.

### Neutral
- **Cream Ground** (`ground`): the page itself, text on the action fill, the menu item hover, and the selection text.
- **Plate Paper** (`paper`): the panel behind each project figure and the pager links; nothing large-scale, so the page never shows a band of a second cream.
- **Deep Paper** (`paper-deep`): one tone step down, for the floating menu sheet and the pager link hover.
- **Cobalt Ink** (`ink`): all text, the H mark, the G1's route and waypoint rings, the selection fill. The G1 sprite is recoloured to this ink.
- **Muted Ink** (`muted`): captions, dates, meta labels, the hero hint, footer link lists, and quote attributions.
- **Paper Edge** (`border`): the one line colour: section rules, record rows, about facts, the Experience timeline, tag outlines, figure edges, write-up tables, and the command palette.

### Named Rules
**The Two Inks Rule.** Type and drawing are cobalt on cream; Clay marks numbers and current work and nothing else. Pictures are never recoloured: photographs and project figures show their own colours (Harvey, 2026-11-28).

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

Every section opens with `sec-head`: a fine rule, the headline on the left, the Specter line on the right. Work is the lead project across the row (figure 7fr, text 5fr), then the other four in a grid of two; each card is a figure panel, then org and dates, title, one line, the clay result, and up to four stack tags. About is the paragraph (8 columns) with three ruled facts beside it. Experience is two columns, Now and Before, each on a fine timeline. People are three equal photographs. Research is four ruled groups in a grid of two: Papers, Awards, Education, Skills. Write-ups open with a paper sheet split 42:58 (text left, the figure whole on the right with its caption), then a 3-column side rail against a 7-column text column. Everything collapses to one column at 860px.

## Elevation & Depth

Flat. There are no shadows, no gradients, no blur. Depth is a tone step: Cream Ground, then Plate Paper for cards and figure panels, then Deep Paper for the floating menu sheet and hovered pager links. The hero etching fades into the paper by its own art, not by a gradient overlay.

**The Tone Step Rule.** To lift something, move it one paper tone deeper. Never add a shadow, border, or blur.

## Shapes

The hero, the write-up head and the footer are not containers; they sit on the ground. Pager links take a 28px radius (`card`); figure panels take 16px (`lg`) and the figures inside them 8px (`figure`). Photographs are square-cornered. Actions (buttons, the search button, the skip link) are fully round; the menu sheet is 16px with 10px items inside it. The H mark is an ink square with rounded corners.

**The Figure Edge Rule.** A project figure has an 8px radius and a 1px Paper Edge outline, so white charts and screens hold their edge on paper; photographs stay square with no frame.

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
A plain bar: the H mark, four section links with ink-in underlines, a round search button, and the Resume button. On the home page it rides over the hero etching's sky. Under 860px the links and search hide and a Menu disclosure opens a Deep Paper sheet that floats on its tone step and fades in.

### Figure panels
A real figure from the project on a Plate Paper panel (16px radius, 3:2, inner padding), the image with a Paper Edge outline and an 8px radius. Charts and diagrams (`fit: contain`) sit whole; screens and runs (`fit: cover`) crop from the top. The whole card is the link; on hover the figure scales to 1.02 and the title inks its underline.

### Scenery
Between sections the page walks across campus: edge-to-edge strips of etched Stanford landscape (Palm Drive after Work, the Quad's arcade and Memorial Church after Experience, Green Library with Hoover Tower after People), then the Dish in the footer. Each etching has its paper lifted to the Cream Ground and every edge faded into it by `fade` in the art pipeline, so the strip has no box. A strip stands in for the gap before the next section (`src/components/Scenery.astro`); it is decorative and hidden from assistive tech and from print.

### Tags and marks
Stack tags are small outlined pills in Muted Ink. A Clay dot marks current work. Experience roles hang on a 1px timeline, each with a 10px ring (filled Clay while current).

### The Walking G1 (signature)
On the hero lawn the G1 sprite walks HARP's waypoint model (`src/lib/route-model.ts`) along a dotted ink route between three faint ink rings; the next ring brightens. Click or tap the lawn to give it a new waypoint, marked by an Action Cobalt ring that drops in. Under reduced motion it jumps to the waypoint instead of walking.

### Motion
One weighted ease (`cubic-bezier(0.22, 1, 0.36, 1)`). On load the name rises line by line through a mask and the hero sentence follows; sections rise 24px and fade in once, their parts staggered 80ms; plates scale slowly on hover; pages cross-fade by view transition. Reduced motion drops all travel and the view transition.

## Do's and Don'ts

### Do:
- **Do** show photographs and project figures in their own colours.
- **Do** keep Action Cobalt for the action and the focus ring; one primary button per group.
- **Do** set text at the five sizes only, and fit the name margin to margin.
- **Do** keep one ground tone across the page; lift every etching's paper to the Cream Ground so it meets the page with no seam.
- **Do** put pager links at 28px, figure panels at 16px, figures at 8px, and leave photographs square.
- **Do** lift with a paper tone step.
- **Do** drop travel under reduced motion.

### Don't:
- **Don't** add gradients, shadows, glass or blur, eyebrow or kicker labels, or monospace. Lines are 1px Paper Edge and only structural.
- **Don't** use AI-drawn pictures for projects; show the work itself.
- **Don't** describe work in progress with negative wording on the home page; give the line and leave the number out.
- **Don't** add a second typeface, italics, or capitals.
- **Don't** add a dark theme or a theme toggle.
- **Don't** bring back the night poster, elaya, launch film, or open-design systems.

## Decisions

- 2026-11-28: direction taken from Harvey's reference, an engraved cobalt-on-cream footer. Light only, cream paper and cobalt ink.
- 2026-11-28: the dark night poster, elaya (Geist, black, gold), launch film, and open-design systems are retired.
- 2026-11-28 (Harvey: "gaps in the palette", "seamless"): the hero, footer and write-up head lose their paper cards; the Quad and Dish etchings have their paper lifted to the ground; the hero no longer clips the name's descender; section gaps tightened.
- 2026-11-28 (Harvey: "the background seems monotone"): etched landscape strips of Palm Drive, the arcade and Green Library return the old version's scene-per-section rhythm in the new ink.
- 2026-11-28 (polish): the scattered plates and the duotone filter are gone; project etchings replaced by real figures; Clay added as a second ink; fine rules, tags and the Experience timeline added; the home page went from about 12 screens to 8.
