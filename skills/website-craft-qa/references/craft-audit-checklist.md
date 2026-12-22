# Website Craft Audit Checklist

Run every check before declaring an editorial, brand, or portfolio website complete.

---

## Gate 1: Brief fidelity and anti-slop

- [ ] Aesthetic register matches `SITE-BRIEF.md` cleanly across every section (not only in the hero)
- [ ] Chromatic tokens hold the 90/8/2 ratio (canvas, subtle surface, ink, single accent)
- [ ] Zero generic SaaS patterns from the rejection list (no icon-badge 3-card rows, no neon mesh gradients, no heavy drop shadows)
- [ ] Zero banned AI copy tropes ("elevate," "seamless," "cutting-edge," "crafted with passion")
- [ ] Zero placeholder text ("Lorem ipsum," `[Insert]`, "TBD")

---

## Gate 2: Typography and contrast

- [ ] `document.fonts` confirms all display, body, and mono weights loaded cleanly
- [ ] Exactly one `<h1>` per page with sequential `h1 -> h2 -> h3` hierarchy
- [ ] Hero display type scales fluidly (`clamp()`) without awkward mid-word wrapping or clipping
- [ ] Body copy sits at `16px+` with line length capped (`45ch` to `75ch`)
- [ ] Tabular numerals enabled (`tabular-nums`) on index numbers, dates, and specification tables
- [ ] Normal body text passes `4.5:1` contrast against actual background (including dark surfaces and scrims)
- [ ] Large display text (`24px+`), hairline UI controls, and focus rings pass `3.0:1`

---

## Gate 3: Responsive layout and mobile ergonomics

- [ ] Tested at `375x812`, `768x1024`, `1024x768`, and `1440x900`
- [ ] Zero horizontal overflow (`scrollWidth <= innerWidth`) at every tested width
- [ ] `position: sticky` panels function on desktop (no ancestor `overflow: hidden` breaking stickiness)
- [ ] Above-the-fold composition frames the headline, orientation context, and focal element cleanly without excessive vertical cropping
- [ ] Mobile navigation drawer opens, closes on link click or `Escape`, and locks/restores focus cleanly
- [ ] Interactive buttons, links, and index rows reach at least `44x44` CSS px on mobile touch viewports

---

## Gate 4: Motion, media, and stability

- [ ] Above-the-fold hero reveals immediately on load without waiting for scroll or artificial preloader overlays
- [ ] Full-page scroll leaves zero elements stuck at `opacity: 0`
- [ ] Animations touch GPU-composited properties only (`transform`, `opacity`, simple `clip-path`)
- [ ] `@media (prefers-reduced-motion: reduce)` tested: all content appears immediately with zero jarring movement
- [ ] Every `<img>` reports `complete === true && naturalWidth > 0`
- [ ] Every visual frame sets explicit `aspect-ratio` or `width`/`height` attributes (zero layout jump)
- [ ] All `<svg>` graphics and brand marks render sharply at retina scaling without clipped viewboxes

---

## Gate 5: Accessibility and launch hygiene

- [ ] Entire page operable via `Tab`, `Shift+Tab`, `Enter`, and `Escape` alone
- [ ] Skip link (`Skip to content`) present as first focusable link and moves focus to `<main>`
- [ ] Custom `:focus-visible` indicator clearly visible on every button, link, and form field
- [ ] Meaningful images carry descriptive `alt` text; decorative images carry `alt=""`
- [ ] External links opening in new tabs include `rel="noopener noreferrer"`
- [ ] `<html lang="...">`, `<title>`, `<meta name="description">`, Open Graph tags, and favicon present
- [ ] Zero console errors, uncaught promise rejections, or 404 network asset requests
