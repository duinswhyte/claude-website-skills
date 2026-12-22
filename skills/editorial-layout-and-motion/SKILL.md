---
name: editorial-layout-and-motion
description: "Architect original, non-template page compositions, asymmetric editorial grids, and GPU-friendly motion choreography for high-craft websites. Replaces generic centered SaaS layouts with intentional spatial pacing, varied section topologies, and disciplined kinetic polish. Use this skill whenever planning a website's wireframe, hero structure, project gallery layout, archive index, footer topology, scroll reveals, hover interactions, or animation timing. Triggers on layout design, asymmetric grid, editorial layout, page composition, section choreography, motion design, scroll animation, hero layout, portfolio grid, hover preview, wireframe. Also triggers when a website feels flat, repetitive, or overly boxy and needs architectural spatial rhythm."
category: design-and-copy
catalog_summary: "Asymmetric editorial grid topologies, spatial pacing, and GPU-smooth motion choreography"
display_order: 2
---

# Editorial Layout and Motion

Layout dictates where attention rests; motion dictates how the page feels alive without noise.

This skill breaks Claude out of symmetrical SaaS card defaults by structuring asymmetric section topologies, contrasting spatial densities, and physics-grounded motion systems. It consumes `SITE-BRIEF.md` and `TYPE-AND-COPY.md` to emit a concrete spatial and kinetic blueprint for `editorial-frontend-build`.

---

## When to use

- Designing the spatial wireframe and grid ratios for an editorial, brand, or portfolio site
- Selecting non-cliché hero, showcase, index, and footer section architectures
- Planning entrance choreography, scroll reveals, sticky narrative splits, and hover states
- Rescuing an overly uniform, boxy, or overly animated page layout

## When NOT to use

- Establishing brand aesthetics, color palettes, or anti-cliche rejections (use `editorial-direction`)
- Selecting font pairings, fluid type scales, or writing copy (use `editorial-typography-and-copy`)
- Writing production CSS custom properties, HTML markup, or React components (use `editorial-frontend-build`)
- Auditing live animation frame rates, overflow bugs, or reduced-motion support (use `website-craft-qa`)

---

## Required inputs

- `SITE-BRIEF.md` (aesthetic register, corner posture, motion tempo, rejection list)
- `TYPE-AND-COPY.md` (copy sections, headline lengths, aspect ratios of visual assets)
- Target viewport range (desktop `1440px+`, tablet `768px`, mobile `375px` to `390px`)

---

## The framework: spatial originality + 4 kinetic layers

### Part A: Spatial originality rules

1. **Break bilateral symmetry deliberately.** Avoid centering every hero, stacking three identical feature boxes, and mirroring every section. Alternate asymmetric ratios (`5:7`, `4:8`, `7:5`), place titles on left rails (`3` cols) with prose indented (`cols 5-11`), or offset vertical columns with staggered top margins on desktop.
2. **Pace density across bands.** Never stack two identical visual weights back to back. Follow an expansive, high-whitespace display hero with a tight `1px`-ruled metadata ledger, then an asymmetric photography showcase, then a quiet `58ch` essay band.
3. **Choose distinct section topologies.** Pick hero, work showcase, index, and footer blueprints from [`references/layout-topologies.md`](references/layout-topologies.md) so the page reads as custom-designed architecture rather than cloned rows.
4. **Use hairline structure or borderless breath, not muddy cards.** On editorial sites, separate items with `1px` structural lines and generous padding rather than rounded grey boxes with soft drop shadows.
5. **Respect above-the-fold clarity.** Regardless of layout creativity, the primary title, orientation cue, and visual focal point must land clearly within the initial desktop (`1440x900`) and mobile (`390x844`) viewports without awkward clipping.

### Part B: The 4 kinetic layers

Every movement must earn its place and reinforce the register's tempo in [`references/motion-choreography.md`](references/motion-choreography.md):

1. **Hero load choreography (0 to 700ms).** Above-the-fold elements animate immediately on load with disciplined staggers (`0ms` meta stamp, `80ms` clipped baseline headline, `180ms` standfirst, `240ms` media curtain). Never gate the hero behind a scroll observer or full-screen fake preloader that delays first paint.
2. **Scroll-linked spatial rhythm.** Use single-pass `IntersectionObserver` reveals (`once: true`, subtle `16px` to `24px` Y-shift plus opacity) or CSS `position: sticky` narrative splits where a fixed specification rail accompanies scrolling media plates.
3. **Tactile micro-interactions.** Craft high-precision hover responses: directional link underline sweeps, gentle `scale(1.03)` zoom inside `overflow: hidden` media frames, or an archive index where hovering or keyboard-focusing a project row crossfades a pinned preview plate.
4. **Physics and reduced-motion contract.** Animate only GPU-composited properties (`transform`, `opacity`, simple `clip-path`). Ban animating `height`, `width`, `top`, `left`, or `margin`. Wrap transitions in `@media (prefers-reduced-motion: reduce)` so sensitive users get immediate crisp state changes.

---

## Workflow

1. **Map content to topologies.** Read [`references/layout-topologies.md`](references/layout-topologies.md) and assign a distinct spatial pattern to each section in `TYPE-AND-COPY.md` (no two consecutive sections share the same grid split).
2. **Set grid geometry and collapse behavior.** Define desktop track columns (typically 12-column with explicit gutters and outer margins), tablet adaptations, and single-column mobile order where captions and primary imagery still pair logically.
3. **Specify visual framing.** Lock exact aspect ratios (`4:5`, `16:10`, `3:2`, `1:1`) per media slot so layouts never shift on load.
4. **Choreograph the 4 motion layers.** Consult [`references/motion-choreography.md`](references/motion-choreography.md) to set exact easing curves, duration tokens, stagger offsets, hover rules, and reduced-motion fallbacks.
5. **Audit against template sameness.** Check the wireframe visually: if it reads like a centered navbar + gradient hero + 3 cards + 4-col footer, redesign the offending sections before writing code.
6. **Emit `LAYOUT-AND-MOTION.md`.** Populate [`references/layout-wireframe-template.md`](references/layout-wireframe-template.md) for `editorial-frontend-build`.

---

## Failure patterns

- **Symmetrical 3-card row addiction.** Dropping three equal rounded cards with icon circles onto every section destroys editorial authority immediately.
- **Fake preloader curtains.** Blocking the user for 2 seconds with a counting percentage overlay hurts usability and LCP. Load the hero cleanly and fast.
- **Bounce springs on literary or luxury sites.** Over-damped playful bounce easings (`cubic-bezier(0.68, -0.55, 0.27, 1.55)`) feel cheap on Tactile Paper, Swiss, or Dark Atmospheric registers. Use crisp expo-out curves (`cubic-bezier(0.16, 1, 0.3, 1)`).
- **Layout-thrashing animations.** Animating `height`, `margin-top`, or `box-shadow` across dozens of scroll elements drops frames on mobile devices.
- **Desktop choreography that breaks mobile.** Sticky horizontal scroll traps or absolute overlapping text blocks often collide or cause horizontal overflow at `375px`. Always design the mobile stacking order explicitly.

---

## Output format

Deliver a section-by-section `LAYOUT-AND-MOTION.md` spec (or apply directly when generating code) built from [`references/layout-wireframe-template.md`](references/layout-wireframe-template.md):

1. Global Grid System (max-width, gutter, outer margin, breakpoint collapse rules)
2. Section Sequence & Topology Map (grid column spans, aspect ratios, spacing offsets per section)
3. Motion Token Contract (primary easing, secondary easing, duration scale, reduced-motion behavior)
4. Choreography Script (hero load sequence, scroll reveals, sticky/interactive moments, hover physics)

---

## Reference files

- [`references/layout-topologies.md`](references/layout-topologies.md) - Editorial hero, showcase, archive index, narrative split, and footer blueprints that avoid template sameness.
- [`references/motion-choreography.md`](references/motion-choreography.md) - GPU-only easing curves, masked baseline reveal patterns, sticky split mechanics, hover preview swaps, and reduced-motion contracts.
- [`references/layout-wireframe-template.md`](references/layout-wireframe-template.md) - Fillable layout and motion specification template.
