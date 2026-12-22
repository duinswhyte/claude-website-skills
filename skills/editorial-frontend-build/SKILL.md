---
name: editorial-frontend-build
description: "Implement high-craft editorial, brand, and portfolio websites in semantic HTML, CSS, JavaScript, Tailwind, or React/Next.js from direction, typography, layout, and motion specs. Translates custom tokens, asymmetric grids, fluid clamp typography, and GPU-smooth interactions into accessible, responsive production code. Use this skill whenever building pages, writing stylesheets, wiring scroll/hover interactions, structuring components, or porting a creative brief into working web code. Triggers on build website, code the site, HTML CSS, frontend build, implement design, Tailwind editorial, React portfolio, Next.js marketing site, responsive layout, CSS custom properties. Also triggers when turning creative direction and layout wireframes into live files."
category: build
catalog_summary: "Semantic HTML/CSS, token architecture, accessible interactions, and framework patterns"
display_order: 1
---

# Editorial Frontend Build

Craft lives in the markup, tokens, and browser behavior, not only in the mockup.

This skill implements `SITE-BRIEF.md`, `TYPE-AND-COPY.md`, and `LAYOUT-AND-MOTION.md` in crisp, semantic, accessible frontend code. Principles stay stack-agnostic in this file; copy-ready vanilla HTML/CSS/JS and React/Tailwind patterns live in `references/`.

---

## When to use

- Translating creative direction, type, copy, and layout specs into working web pages
- Setting up CSS custom properties, fluid type scales, and structural hairline rules
- Building accessible interactive elements (mobile nav drawers, archive hover previews, focusable monograph links)
- Writing clean, responsive HTML/CSS/JS or React/Next.js components without framework template bloat

## When NOT to use

- Deciding colors, registers, or visual thesis upfront (use `editorial-direction`)
- Choosing fonts or drafting editorial headlines and copy (use `editorial-typography-and-copy`)
- Planning section topologies or animation timing curves (use `editorial-layout-and-motion`)
- Running final DOM, contrast, responsiveness, and motion audits (use `website-craft-qa`)

---

## Required inputs

- `SITE-BRIEF.md` (chromatic tokens, corner posture, rejection list)
- `TYPE-AND-COPY.md` (font imports, clamp scale, final copy deck)
- `LAYOUT-AND-MOTION.md` (section topologies, desktop/mobile grid rules, choreography script)
- Target stack (vanilla HTML/CSS/JS, Astro, Next.js/React, or Tailwind CSS)
- Real or curated media assets (photography URLs/local files, inline SVGs, captions, dimensions)

If upstream specs were skipped, pause briefly to lock register, chromatic tokens, font pairing, and section order before emitting code.

---

## The framework: 6 implementation standards

### 1. Token-first CSS architecture

Define every color, surface, ink, border, font family, fluid size, spacing unit, and easing curve once as CSS custom properties in `:root` (see [`references/css-tokens-and-surfaces.md`](references/css-tokens-and-surfaces.md)).

- Reference tokens everywhere; never scatter raw hex codes inside components.
- Match corner posture strictly from the brief (`--radius-frame: 0px` for Swiss/Archival, `8px` for Warm Modernist).
- Use `--border-hairline` (`1px`) and subtle `--bg-surface` tonal shifts for depth instead of heavy blurred drop shadows.

### 2. Semantic HTML5 and document outline

Write markup a screen reader and search crawler understand effortlessly:

- Use `<header>`, `<nav aria-label="...">`, `<main id="main">`, `<section>`, `<article>`, `<figure>` with `<figcaption>`, and `<footer>`.
- Include a visible-on-focus skip link (`<a href="#main" class="skip-link">Skip to content</a>`) at the top of `<body>`.
- Maintain strictly one `<h1>` per page with sequential heading levels (`h1 -> h2 -> h3`, never `h1 -> h4`).
- Never build interactive controls out of clickable `<div>` elements; use `<a href>` for navigation and `<button type="button">` for state toggles.

### 3. Media framing and zero layout shift

Protect visual rhythm during network loads:

- Wrap photography in aspect-locked containers (`aspect-ratio: 4 / 5`, `16 / 10`, `3 / 2`) with `overflow: hidden` and `object-fit: cover`.
- Supply explicit `width` and `height` attributes on `<img>` tags to prevent cumulative layout shift (CLS).
- Provide descriptive `alt` text on meaningful work plates and `alt=""` on purely decorative textures.
- Never place broken image URLs, raw placeholder boxes, or watermarks in final builds; use authentic photography, crisp inline SVGs, or bespoke typographic specimens.

### 4. Resilient responsive geometry

Design layouts that breathe on `1440px+` ultrawide screens and read cleanly at `375px`:

- Enforce `box-sizing: border-box` and prevent unintended horizontal overflow without hiding legitimate sticky parents (`overflow-x: clip` on `body`, never `overflow: hidden` which breaks `position: sticky`).
- Keep touch targets (`nav a`, `button`, interactive rows) at least `44px` tall/wide on touch viewports.
- Build mobile drawers with `aria-expanded`, `Escape` key dismissal, focus management, and proper body scroll locking.

### 5. Progressive enhancement for motion and JS

Animations should elevate the experience without ever hiding content if a script fails:

- Inject `document.documentElement.classList.add('js-ready')` via a tiny synchronous `<script>` in `<head>`. Scope hidden pre-reveal CSS states to `.js-ready [data-reveal]`.
- Observe elements once with `IntersectionObserver` (`threshold: 0.12`) and unobserve immediately after reveal.
- Honor `@media (prefers-reduced-motion: reduce)` globally in CSS and skip stagger timeouts in JS when reduced motion is active.

### 6. Intentional micro-craft details

Small browser refinements separate bespoke sites from rushed templates:

- Style `::selection` with the project accent and contrasting ink.
- Customize `:focus-visible` with a crisp `2px solid var(--accent)` and `3px` offset rather than removing outlines.
- Set `-webkit-font-smoothing: antialiased` only when paired with sufficient ink weight on dark surfaces; keep contrast numbers verified.
- Load Google Fonts / Fontshare with `<link rel="preconnect">` and `display=swap`, importing strictly the used weights and italics.

---

## Workflow

1. **Bootstrap tokens and fonts.** Author the `:root` token stylesheet from [`references/css-tokens-and-surfaces.md`](references/css-tokens-and-surfaces.md) and wire font preconnects in `<head>`.
2. **Build the semantic HTML skeleton.** Implement landmarks, skip link, single `<h1>`, and the complete copy deck before styling flourishes.
3. **Lay out desktop 12-column and mobile collapse grids.** Implement each section topology from `LAYOUT-AND-MOTION.md` using [`references/html-css-patterns.md`](references/html-css-patterns.md) or [`references/react-tailwind-patterns.md`](references/react-tailwind-patterns.md).
4. **Wire interactions and motion choreography.** Add masked baseline reveals, single-pass `IntersectionObserver` hooks, directional link sweeps, mobile nav drawer logic, and archive preview crossfades.
5. **Audit media, links, and states.** Confirm every asset path, `<title>`, `<meta name="description">`, Open Graph tag, favicon, and form/hover/focus state works cleanly.
6. **Hand off to `website-craft-qa`.** Verify the live rendered output across viewports and checklists before calling the site done.

---

## Failure patterns

- **Using `overflow-x: hidden` on `html, body`.** Breaks `position: sticky` split sections across browsers; use `overflow-x: clip` instead.
- **Content trapped invisible.** Hiding elements at `opacity: 0` without a `.js-ready` guard leaves blank sections if JS errors or crawlers snapshot early.
- **Hardcoded Tailwind generic grays.** Slipping back into `bg-slate-900`, `text-gray-400`, `rounded-2xl shadow-lg` erases the custom register defined in `SITE-BRIEF.md`.
- **Unstyled `<button>` or removed focus outlines.** Stripping `outline: none` without a `:focus-visible` ring fails accessibility and feels unfinished on keyboard navigation.
- **Broken responsive typography.** Setting static `96px` headlines without `clamp()` overflows `375px` mobile viewports horizontally.

---

## Output format

Deliver clean, runnable, well-structured project files matching the target stack:

- **Static / Vanilla build:** `index.html` (plus additional route HTML pages if multi-page), `styles/tokens.css`, `styles/main.css`, `scripts/motion.js`, and inline or `assets/` SVGs.
- **Framework build (React / Next.js / Astro):** `styles/tokens.css` mapped cleanly to utility/theme variables, semantic layout shell, modular section components, accessible interactive client hooks, and verified metadata config.

---

## Reference files

- [`references/css-tokens-and-surfaces.md`](references/css-tokens-and-surfaces.md) - Production `:root` token system, fluid spacing/type scale, hairline dividers, noise grain overlay, and focus/selection rules.
- [`references/html-css-patterns.md`](references/html-css-patterns.md) - Complete accessible vanilla HTML/CSS/JS implementations for editorial heroes, sticky narrative splits, interactive archive tables, and mobile drawers.
- [`references/react-tailwind-patterns.md`](references/react-tailwind-patterns.md) - Mapping custom editorial tokens into Tailwind CSS and React/Next.js components without falling back into generic SaaS card patterns.
