---
name: editorial-typography-and-copy
description: "Design expressive typographic systems and write human, publication-grade website copy for editorial, brand, and portfolio websites. Pairs curated display/body/mono typefaces, fluid clamp scales, optical tracking, and crisp microcopy free of generic AI filler. Use this skill whenever selecting website fonts, setting typographic hierarchy, writing headlines, standfirsts, project case studies, studio bios, or microcopy, or replacing bland placeholder copy. Triggers on typography, font pairing, type scale, editorial copy, portfolio copy, brand voice, headline writing, clamp typography, microcopy, rewrite website text. Also triggers when a site feels typographically flat or reads like generic AI marketing copy."
category: design-and-copy
catalog_summary: "Expressive web font pairings, fluid type scales, optical spacing, and human editorial copy"
display_order: 1
---

# Editorial Typography and Copy

Typography is 70 percent of a distinctive editorial website, and authored language is the voice that makes the typography worth reading.

This skill pairs expressive, character-rich web fonts with fluid type geometry and disciplined editorial copywriting. It consumes `SITE-BRIEF.md` from `editorial-direction` and produces a concrete type scale and copy deck ready for `editorial-layout-and-motion` and `editorial-frontend-build`.

---

## When to use

- Choosing display, body, and metadata fonts that match a brand or portfolio register
- Defining fluid `clamp()` type ramps, optical tracking, line heights, and column measures
- Writing homepage theses, studio statements, case-study narratives, archive metadata, and directional CTAs
- Auditing and rewriting generic AI-sounding copy ("elevate," "seamless," "crafted with passion")

## When NOT to use

- Setting the overall visual register, color palette, or project thesis (use `editorial-direction`)
- Designing asymmetric page layouts, grid ratios, or animation choreography (use `editorial-layout-and-motion`)
- Writing semantic CSS files, font-face imports, or HTML/React templates (use `editorial-frontend-build`)
- Checking live DOM contrast, missing font weights, or clipped headlines (use `website-craft-qa`)

---

## Required inputs

- `SITE-BRIEF.md` (specifically the aesthetic register, target reader, and primary action)
- Real or structured facts about the studio, creator, products, or works (names, years, locations, mediums, materials, real outcomes)
- Number and depth of pages or sections needing copy (hero, manifesto, work cards/index, about, footer colophon)

If real project details are missing, write concrete placeholder structures clearly bracketed (`[Year]`, `[Material]`) or generate realistic domain-grounded copy clearly marked as sample copy. Never invent fake client awards or fabricated metrics.

---

## The framework: 5 typographic and editorial rules

### 1. Three-voice font architecture

Avoid single-font flatness and generic SaaS sans defaults (`Inter`, `Roboto`, `Open Sans`) for display titles. Assign three clear typographic roles using [`references/font-pairings-library.md`](references/font-pairings-library.md):

- **Display voice:** Carries personality at large sizes (high-contrast editorial serif, sculptural grotesque, or expressive variable display). Use real font weights and true italics.
- **Body voice:** Optimized for quiet, effortless reading (`16px` to `18px`, clean x-height, crisp punctuation).
- **Metadata / Index voice:** Monospace or small-caps technical sans for folio numbers, dates, locations, specs, and labels (`tabular-nums`, `0.06em` to `0.1em` tracking).

Limit to two or at most three font families total. Load only the exact weights and italic styles used.

### 2. Fluid scale and extreme contrast

Timid size ratios (`2rem` H1 vs. `1rem` body) create dull hierarchy. Editorial hierarchy relies on bold contrast between monumental display lines and disciplined micro-labels:

- **Hero display:** Fluid `clamp(2.75rem, 6vw + 1rem, 6.75rem)` with tight leading (`0.94` to `1.06`) and negative tracking (`-0.025em` to `-0.04em`).
- **Section titles:** `clamp(1.75rem, 3vw + 0.75rem, 3.25rem)`, leading `1.08` to `1.18`, tracking `-0.02em`.
- **Body copy:** `1rem` to `1.125rem` (`16px` to `18px`), leading `1.55` to `1.68`, capped at `45ch` to `65ch` line length so eyes never lose track across wide viewports.
- **Metadata labels:** `0.75rem` to `0.8125rem` (`12px` to `13px`), uppercase or tabular numerals, generous tracking (`0.06em` to `0.10em`).

Apply `text-wrap: balance` on multi-line display headings and `text-wrap: pretty` on body paragraphs to prevent orphan trailing words.

### 3. Intentional inline contrast

Editorial headlines gain texture through subtle typographic shifts within a single phrase rather than rainbow pill badges:

- Switch one key noun or verb into true italic serif inside an upright grotesk or serif headline.
- Use weight contrast (`300` light paired with `600` semibold) or muted secondary ink (`--ink-muted`) for parenthetical qualifiers.
- Use crisp inline index numerals (`01`, `02`) set in `font-variant-numeric: tabular-nums`.

### 4. Authored language over AI marketing clichés

Every line on the site must sound like an actual human with domain taste wrote it. Follow [`references/editorial-copy-playbook.md`](references/editorial-copy-playbook.md):

- **Lead with specifics, not abstractions.** Name materials, processes, locations, constraints, and real work ("Architectural millwork in Oregon white oak") rather than vague promises ("Crafting timeless bespoke experiences").
- **Kill banned filler phrases.** Eliminate "elevate," "unlock," "seamless," "reimagine," "passionate team," "cutting-edge," "next-generation," and "where X meets Y."
- **Write short standfirsts.** A hero standfirst does its job in 14 to 24 words. Cut filler adverbs and repetitive adjectives.

### 5. Directional microcopy and pacing

Labels, navigation links, captions, and CTAs signal craft as loudly as hero headlines:

- Replace generic buttons ("Learn More," "Get Started," "Submit") with specific, low-hype invitations ("Explore 2026 commissions," "Read the studio monograph," "Request a material sample").
- Give photography captions real editorial utility: `Fig. 02: Douglas fir reception desk, Portland (2025)`.
- Pace sections so dense index metadata alternates with short, punchy thesis statements.

---

## Workflow

1. **Read `SITE-BRIEF.md`.** Confirm the aesthetic register, target reader, and primary action.
2. **Select the three-voice pairing.** Consult [`references/font-pairings-library.md`](references/font-pairings-library.md) and lock exact display, body, and metadata families, weights, optical tracking, and fallback stacks.
3. **Define the fluid type scale.** Map every token (`--text-display`, `--text-h1`..`--text-h3`, `--text-lead`, `--text-body`, `--text-meta`) with `clamp()` bounds, line-heights, letter-spacing, and `max-width` measures.
4. **Draft the copy deck top to bottom.** Use [`references/editorial-copy-playbook.md`](references/editorial-copy-playbook.md) to draft navigation labels, hero thesis + standfirst, work summaries, studio bio, metadata columns, CTAs, and footer colophon.
5. **Run a cliché scrub.** Inspect every sentence against the banned AI-slop list and replace vague adjectives with concrete nouns and verbs.
6. **Emit the Type & Copy Spec.** Populate [`references/copy-and-type-template.md`](references/copy-and-type-template.md) for handoff to `editorial-layout-and-motion` and `editorial-frontend-build`.

---

## Failure patterns

- **Defaulting to unstyled geometric sans everywhere.** Using `Inter` at regular and bold with standard `1.5` line height across every element makes an editorial site look like an admin dashboard.
- **Unchecked tracking at display sizes.** Large headlines (`56px+`) left at `0em` letter-spacing look loose and amateurish; tighten negative tracking proportionally to size.
- **Wall-to-wall wide prose.** Letting body paragraphs stretch past `75ch` across a `1400px` container ruins reading comfort. Enforce measure caps.
- **Canned AI copy tropes.** Headlines beginning with "Elevating...", "Empowering...", or "Transforming..." instantly signal low-effort generation.
- **Vague CTAs and fake filler.** Using "Click here," "Lorem ipsum," or invented client praise breaks editorial trust immediately.

---

## Output format

Produce a unified `TYPE-AND-COPY.md` specification (or supply both sections inline when generating a site directly) based on [`references/copy-and-type-template.md`](references/copy-and-type-template.md):

1. Font Pairing & Loading Spec (Display, Body, Metadata families, exact weights, Google Fonts / Fontshare source, fallback stack)
2. Fluid Type Ramp Table (`clamp()` sizes, line-height, tracking, weight, max-measure)
3. Editorial Voice Guardrails (what the brand sounds like vs. avoids)
4. Complete Section-by-Section Copy Deck (Nav, Hero, Thesis, Selected Works / Archive Rows, About / Practice, Captions, CTAs, Footer Colophon)

---

## Reference files

- [`references/font-pairings-library.md`](references/font-pairings-library.md) - Curated open-source font pairings mapped to the six aesthetic registers, complete with tracking, line-heights, and weight sets.
- [`references/editorial-copy-playbook.md`](references/editorial-copy-playbook.md) - Page narrative arcs, headline formulas, microcopy patterns, and the banned AI-cliché replacement guide.
- [`references/copy-and-type-template.md`](references/copy-and-type-template.md) - Fillable typography scale and copy deck template for downstream layout and build handoff.
