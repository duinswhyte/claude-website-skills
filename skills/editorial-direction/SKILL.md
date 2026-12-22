---
name: editorial-direction
description: "Establish visual direction, aesthetic register, color architecture, and anti-cliche boundaries before designing or coding a high-craft editorial, brand, or portfolio website. Produces a structured SITE-BRIEF.md consumed by typography, layout, motion, and frontend build skills. Use this skill whenever starting a new website, portfolio, studio site, publication, or brand flagship, or when an existing site feels generic or template-bound. Triggers on creative direction, website brief, aesthetic direction, visual identity, color palette, mood board, brand site concept, portfolio direction, redesign aesthetic. Also triggers when the user gives a vague prompt like 'build me a stunning portfolio' or 'make a high-end website for X' and direction needs locking before writing HTML or CSS."
category: direction
catalog_summary: "Visual direction, aesthetic registers, palette discipline, and anti-cliche website briefs"
display_order: 1
---

# Editorial Direction

A memorable website starts with a point of view, not a component library.

This skill translates a project idea, brand story, or vague vibe into an opinionated `SITE-BRIEF.md`. It forces concrete decisions on aesthetic register, chromatic restraint, visual tension, and what the site refuses to look like before a single line of CSS or markup is written.

---

## When to use

- Starting a new portfolio, creative studio, architectural practice, brand flagship, or editorial publication website
- Translating vague requests ("make it feel expensive, kinetic, and original") into concrete visual parameters
- Rescuing an existing website that reads like a default template or generic SaaS landing page
- Setting shared visual boundaries before running `editorial-typography-and-copy` and `editorial-layout-and-motion`

## When NOT to use

- Pairing fonts, setting fluid type scales, or writing page copy once direction is locked (use `editorial-typography-and-copy`)
- Designing asymmetric page grids, section choreography, or scroll animations (use `editorial-layout-and-motion`)
- Writing semantic HTML, CSS tokens, or component code (use `editorial-frontend-build`)
- Auditing a finished site for contrast, motion performance, or responsiveness (use `website-craft-qa`)

---

## Required inputs

- Project name and what the person, studio, or brand actually makes or does
- Target visitor (who is evaluating the work: art directors, founders, collectors, clients, readers)
- Primary action or impression (hire the studio, read the essays, explore an archive, book a commission)
- Optional: 2 to 4 admired reference sites or cultural artifacts (print magazines, monographs, exhibitions, architecture)
- Optional: existing logo, brand colors, or non-negotiable constraints (light/dark preference, photography availability)

If the user provides only a prompt like "build a portfolio for a filmmaker," infer a sharp initial direction from the subject, state your choices clearly, and allow the user to confirm or pivot.

---

## The framework: 5 architectural decisions

Every high-craft editorial, brand, or portfolio site resolves five decisions upfront. Skipping any one causes Claude to drift back toward safe, generic defaults.

### 1. Visual thesis and tension

State the core design idea in one concrete sentence that connects subject matter to visual form. Good theses name a physical or editorial metaphor rather than adjectives.

- Weak: "A clean, modern, sleek portfolio with nice animations."
- Strong: "An archival Swiss monograph where dense index tables alternate with full-bleed architectural plates and razor-sharp hairline rules."

Pair the thesis with one deliberate visual tension: static monumentality vs. kinetic cursor response, warm unbleached paper vs. stark grotesque black type, or dense archival metadata vs. expansive breathing room.

### 2. Aesthetic register

Commit to one primary register from [`references/aesthetic-registers.md`](references/aesthetic-registers.md) rather than blending unrelated trends:

| Register | Core signature | Best fit |
|---|---|---|
| Swiss Editorial | Strict grid math, hairline rules, grotesk/serif contrast, tabular index | Studios, architects, agencies, design systems |
| Tactile Paper | Warm off-white stocks, crisp ink, bookish margins, subtle grain | Writers, ateliers, hospitality, heritage brands |
| Dark Atmospheric | Deep obsidian surfaces, luminous type, spotlight media, quiet restraint | Filmmakers, music, automotive, luxury hardware |
| Kinetic Avant-Garde | Oversized viewport typography, stark contrast, expressive scroll motion | Creative directors, experimental portfolios, drops |
| Archival Index | Dense catalog rows, numbered folios, hover image previews, utilitarian speed | Photographers, type foundries, curators, collections |
| Warm Modernist | Sculptural curves, generous whitespace, editorial serifs, earthy saturation | Craft goods, interior studios, cultural spaces |

### 3. Chromatic architecture (the 90/8/2 rule)

Restraint creates perceived luxury. Limit the working palette to three functional roles:

- **90% Canvas and surface**: primary background and one subtle surface shift (such as `#F6F4EF` paper and `#EDE9E0` stone, or `#0D0E10` charcoal and `#15171A` elevated slate). Avoid pure `#FFFFFF` or `#000000` unless the Swiss register deliberately calls for stark newsprint contrast.
- **8% Ink hierarchy**: primary ink (`>= 7:1` contrast against canvas), muted secondary ink (`>= 4.5:1`), and hairline border (`1px` at 10 to 18 percent opacity, never heavy card drop shadows).
- **2% Accent**: one intentional signal color used strictly for active indicators, editorial markers, or primary CTAs. Never use multi-stop neon purple/cyan gradients or rainbow badges.

### 4. Typographic and spatial posture

State the structural posture without yet picking exact font files (those lock in `editorial-typography-and-copy`):

- **Type voice pairing**: e.g. high-contrast editorial serif display + clean technical mono metadata, or tight heavy grotesk display + readable humanist sans.
- **Scale ambition**: display headlines should command attention (`3x` to `6x` body size on desktop) rather than timid `2x` SaaS headers.
- **Density cadence**: specify how the page breathes (for example, tight header rail, expansive hero title, asymmetric 2-column manifesto, dense project index).

### 5. Explicit rejection list (anti-cliche contract)

Write down at least four patterns banned from the build. The rejection list prevents template inertia downstream:

- No centered hero flanked by two generic pill buttons over a glowing mesh gradient.
- No uniform 3-column feature card grids with rounded icon badges.
- No filler marketing phrases ("elevate," "seamlessly," "crafting digital experiences").
- No heavy drop shadows where crisp spacing or `1px` borders communicate hierarchy better.

---

## Workflow

1. **Extract subject and context.** Identify who the brand or creator is, what artifacts they showcase (case studies, photography, essays, physical products), and who needs to be impressed.
2. **Select the register.** Read [`references/aesthetic-registers.md`](references/aesthetic-registers.md) and pick the single register that fits the craft and audience.
3. **Define the palette and tension.** Lock canvas, secondary surface, primary/muted inks, hairline border, and a single accent. Verify WCAG AA contrast (`4.5:1` body, `3:1` large text) mathematically.
4. **Set the media and authenticity posture.** Decide what visual artifacts carry the page (high-res photography, typographic specimens, SVG architectural marks, interactive previews) and ban generic stock scenes.
5. **Write the rejection list.** Name the specific tropes this project refuses to use.
6. **Emit `SITE-BRIEF.md`.** Use [`references/brief-template.md`](references/brief-template.md) and hand off to `editorial-typography-and-copy` and `editorial-layout-and-motion`.

---

## Failure patterns

- **Adjective soup without concrete decisions.** Saying "minimal, modern, and clean" leaves every font, color, and layout choice generic. Specify exact registers, ratios, and structural metaphors.
- **SaaS template bleed.** Applying startup pricing/feature-card grammar to an editorial brand or creative portfolio makes serious work look synthetic.
- **Over-colored palettes.** Giving four accent colors equal weight destroys focal hierarchy. Hold the 90/8/2 ratio.
- **Skipping the rejection list.** Without explicit bans, downstream frontend generation reverts to rounded-corner cards and soft purple shadows.
- **Contrast blindness on moody surfaces.** Dark charcoal inks on off-black backgrounds or pale taupe on cream often fail AA legibility. Check numbers before finalizing hex codes.

---

## Output format

Save a concise, decision-dense brief at `SITE-BRIEF.md` (or present it inline before building when generating a single-turn site) structured from [`references/brief-template.md`](references/brief-template.md):

1. Project Premise & Target Reader
2. Visual Thesis & Creative Tension
3. Aesthetic Register & Motion Tempo
4. Chromatic Tokens (Canvas, Surface, Primary Ink, Muted Ink, Hairline, Single Accent + contrast notes)
5. Typographic & Spatial Posture
6. Authentic Artifact Plan (photography, type specimens, custom SVG, interactive index)
7. Explicit Rejection List

---

## Reference files

- [`references/aesthetic-registers.md`](references/aesthetic-registers.md) - Six complete editorial, brand, and portfolio aesthetic registers with palette systems, grid behaviors, and motion tempos.
- [`references/brief-template.md`](references/brief-template.md) - Fillable `SITE-BRIEF.md` template consumed by downstream skills.
- [`references/example-studio-brief.md`](references/example-studio-brief.md) - Worked brief for a fictional architecture and object studio demonstrating concrete tokens and anti-cliche discipline.
