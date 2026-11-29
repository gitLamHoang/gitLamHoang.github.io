# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Two readers, weighted equally (Harvey, 2026-11-03):

- **Robotics and AI people**: lab PIs, grad students, team leads. They want to see that Harvey writes real navigation software for a humanoid robot and that his results hold up. Success: they read the HARP work and email him.
- **Internship recruiters** at robotics and AI companies. They skim. Success: within a minute they know who he is, open the CV, and open one write-up.

Both arrive from a link (LinkedIn, CV, email signature, GitHub), on a laptop or a phone.

## Product Purpose

Harvey Phan's portfolio. It shows his robotics and AI work to robotics companies (Tesla, Unitree, Boston Dynamics and the like) and lab people: each project's method and headline result, with the full write-up and its limit one click away.

## Positioning

Minimal, quiet and exact, like an antique engraved print: one Stanford etching with Harvey's G1 walking a waypoint route on the Quad (the same waypoint model as his HARP PRs), his name set as the print's title, and every project shown by a real figure from its own work. Numbers on the home page are headline results; each write-up states the result and its main limit on one quiet line.

## Operating Context

- Static Astro 7 site on GitHub Pages at https://gitlamhoang.github.io, deployed on every push to `main` after tests, type check, and a link check.
- Content lives in data files: projects in `src/content/work/*.md` (frontmatter checked by schema), profile in `src/data/profile.ts`, quotes in `src/data/quotes.ts`.
- HARP media is rendered from real run logs by `scripts/replay/` (MuJoCo replay of a recorded run).

## Capabilities and Constraints

- Pages: home, one write-up per project (`/work/<slug>`), 404. Command palette (⌘K), light only (decided 2026-11-28), print-as-CV stylesheet, per-project link-preview cards captured from the pages (`scripts/og.mjs`).
- Interactive piece: the hero's G1 walks HARP's waypoint model (`src/lib/route-model.ts`); clicking or tapping the lawn gives it a new waypoint.
- Decided 2026-11-28: the HARP replay video, the crowd lab page and the run explorer are removed; the HARP write-up shows a still from the recorded run instead.
- Decided 2026-11-28: home order is Work, About, Experience (Stanford Movement Lab first), People I've met, then Research, awards and education. Projects on the home page show a real figure from the work, one line, the headline number and a few stack tags; the Claim / Result / Limit blocks are gone, and the limit stays as one quiet line on each write-up.
- Decided 2026-11-28 (Harvey): AI-drawn project pictures read as too abstract, so projects show their own figures; photographs are never recoloured; no negative wording such as "no measurements yet" on the home page; add a second elegant colour (clay) and small details.
- Stanford Movement Lab entry (Harvey, 2026-11-28): Humanoid Robots Researcher, Nov 2026 - Present, "Mentored by Takara Truong", "Working on: Reinforcement Learning and Diffusion". No description until Harvey writes one.
- Static output only; no backend, CMS, analytics, contact form, or blog.

## Brand Commitments

- Name: Harvey Phan everywhere; legal name Phan Hoang Lam once in the footer; paper citations keep the published name Phan Hoang Lam. The site is called "Harvey Phan" (decided 2026-11-28; "Harvey's Hub" and its "receipts" line are retired).
- One verified Harvey Specter (Suits) quote per home-page section and on the 404, each matched word for word against an episode transcript. Quotes stay in `src/data/quotes.ts`.
- Copy: direct, specific, sentence case, no em dashes, no excess adjectives, technical and professional.
- Harvey's words for the feel he wants: professional, robust, smooth, minimal, and still very creative, with beautiful animation and graphics. As of 2026-11-28: minimalistic but luxury, clean, professional, captivating, worthy of Tesla, Unitree or Boston Dynamics.
- Rejected before: the "report and instrument" redesign (IBM Carbon structure, Plex type), 2026-11-02, as not different enough.
- Rejected 2026-11-03: the "launch film" redesign (graphite cinema, Switzer), as too simple and not designed well.
- Rejected 2026-11-04: the elaya case-file site (flat black SaaS look), as having "no animations, no nice background, no creative idea".
- Replaced 2026-11-28: the screen-printed night poster of Stanford. New direction from Harvey's reference (an engraved cobalt-on-cream footer): cream paper, one cobalt ink, AI-generated copperplate etchings (the Quad with Hoover Tower and the G1, the Dish in the foothills, one plate per project), one quiet sans (Instrument Sans), the name as a monument.
- Pinned 2026-11-04: impeccable runs the process; the look follows Harvey's reference, an illustrated night poster (the "Villa Castagneto" screenshot): a full-bleed drawn night scene, navy ground, cream and vermilion type, gold outline details, screen-print grain, a condensed poster face for headlines, a classic serif for the nav, vertical side tabs, and a strip along the bottom. The scene is Stanford at night (Hoover Tower, the Main Quad arcades, palms, a full moon) with the G1 walking its waypoints, drawn in code so it can move. Harvey's copy rules still win: dates like LinkedIn.

## Evidence on Hand

- Four projects with sources: HARP predictive crowd navigation, pharmaceutical document processing (AI Engineer Apprenticeship at Pfizer plus a public continuation), EEG classification, NYC mobility forecasting.
- Two co-authored papers with DOIs, IM²C Honorable Mentions 2024 and 2025 (certificate PDFs), experience, education, honors and scores.
- Media: HARP replay video and poster (`public/media/`), project screenshots from his own repos (`src/assets/work/`), three photos with people he has met (`src/assets/people/`), certificate images.
- No testimonials, logos of employers as endorsements, or press. None may be invented.

## Product Principles

1. No claim, metric, or date without a source. Each write-up pairs its measured result with its main limit; the home page shows the headline number only (Harvey, 2026-11-28).
2. Show the work running before describing it.
3. Separate Harvey's part from the team's platform.
4. Pfizer is always the "AI Engineer Apprenticeship" (role AI Engineer Apprentice, Jun to Sep 2026); never "extern" or "externship". The public pharma repo is a public continuation, never Pfizer code. EEG uses 79.9% balanced accuracy on 22 unseen participants.

## Accessibility & Inclusion

WCAG AA contrast in both themes, visible keyboard focus, every control reachable by keyboard, `prefers-reduced-motion` respected, touch targets at least 44 px, no horizontal scroll at 320 px.
