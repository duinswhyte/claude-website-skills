# Layout and Motion Spec Template

Populate this blueprint from `SITE-BRIEF.md` and `TYPE-AND-COPY.md` before writing frontend code.

---

## 1. Global grid system

- **Max container width:** `[e.g., 1440px (or full-bleed bands with 1440px inner rails)]`
- **Desktop columns (1024px+):** `12` columns, gutter `clamp(1rem, 2vw, 2rem)`, outer padding `clamp(1.25rem, 4vw, 3.5rem)`
- **Tablet columns (768px to 1023px):** `[e.g., 8 columns or 2-column asymmetrical collapse]`
- **Mobile columns (< 768px):** `1` column, outer padding `1.25rem` (`20px`)
- **Structural line style:** `[e.g., 1px solid var(--border-hairline) full-bleed section dividers]`

## 2. Section sequence and topology map

| Order | Section | Desktop topology & col spans | Media aspect ratio | Mobile behavior |
|---|---|---|---|---|
| 01 | Header | Single row: logo left, 4 links right, status stamp optional | `n/a` | Logo + accessible menu drawer trigger |
| 02 | Hero | `[Topology name + exact col spans]` | `[e.g., 4:5]` | `[Headline & CTA first, plate below]` |
| 03 | Selected Works | `[Topology name + alternating offsets]` | `[e.g., 16:10 + 4:5]` | `[Single stack, 4:3 plates]` |
| 04 | Practice / Story | `[Col 1-3 label, Col 5-11 prose]` | `[Optional 3:2]` | `[Label above prose]` |
| 05 | Archive / Index | `[Full-width 1px ruled table + hover preview]` | `[4:5 preview]` | `[Stacked metadata rows, tap opens detail]` |
| 06 | Footer | `[Monumental CTA + 1px colophon strip]` | `n/a` | `[Stacked contact links + copyright]` |

## 3. Motion contract

- **Primary easing:** `[--ease-editorial: cubic-bezier(0.16, 1, 0.3, 1)]`
- **Hover duration:** `[320ms]`
- **Reveal duration:** `[650ms]`
- **Reduced motion fallback:** Global `@media (prefers-reduced-motion: reduce)` rule + JS `matchMedia` check skipping scroll stagger delays.

## 4. Interactive choreography script

- **Above-the-fold load (0 to 700ms):**
  1. `0ms`: Header and eyebrow metadata fade in (`opacity 0 -> 1`).
  2. `80ms` / `160ms`: Display headline lines rise from clipped baseline (`translateY(105%) -> 0`).
  3. `240ms`: Standfirst + primary CTA settle; hero plate transitions `scale(1.04) -> 1.0`.
- **Scroll reveals:**
  - Trigger `[data-reveal]` once at `15%` intersection with `20px` Y translation.
  - Ensure `.js-ready` root guard so content never stays hidden without JS.
- **Tactile hover states:**
  - Directional hairline underline sweeps on text links.
  - Inner image `scale(1.03)` inside `overflow: hidden` frames.
  - Archive row hover/focus swaps preview plate via opacity crossfade.
