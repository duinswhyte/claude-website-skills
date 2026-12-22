# Worked Example: Kestrel Timberworks (`SITE-BRIEF.md`)

A completed brief demonstrating how `editorial-direction` turns a client concept into concrete visual rules before any typography, layout, or code is written.

---

## 1. Project premise and audience

- **Project / brand name:** Kestrel Timberworks
- **What it is:** A Pacific Northwest architectural millwork and bespoke furniture workshop crafting solid-timber tables, joinery, and commercial interiors.
- **Primary reader:** Residential architects, hospitality interior directors, and design-literate homeowners commissioning custom work.
- **Primary goal:** Demonstrate material mastery through four detailed project monographs and route serious inquiries to a studio commission page.

## 2. Visual thesis and creative tension

- **Visual thesis (one sentence):** A tactile architectural monograph printed on unbleached drafting stock where monumental wood-grain photography meets shop-drawing index precision.
- **Deliberate tension:** Warm organic timber photography vs. crisp, sharp-cornered drafting-table grid rules.

## 3. Aesthetic register and motion tempo

- **Primary register:** Tactile Paper (with Swiss Editorial index discipline for project specifications).
- **Corner posture:** Sharp `0px` on photography plates and grid cells; subtle `2px` on interactive form inputs.
- **Surface depth rule:** `1px` warm hairline dividers and tonal linen surface shifts; zero blurred drop shadows.
- **Motion character:** Deliberate and weighted (`550ms`, `cubic-bezier(0.16, 1, 0.3, 1)`). Headlines reveal cleanly from clipped baselines; gallery plates settle gently from `1.04` scale to `1.0`.

## 4. Chromatic tokens (90 / 8 / 2 rule)

| Role | Hex / RGBA | Contrast note |
|---|---|---|
| Canvas (`--bg-canvas`) | `#F4EFE6` | Warm unbleached paper base |
| Surface Alt (`--bg-surface`) | `#EAE2D4` | Linen band for spec drawers and quote blocks |
| Primary Ink (`--ink-primary`) | `#1A1714` | `15.4:1` on canvas |
| Muted Ink (`--ink-muted`) | `#5B5349` | `6.1:1` on canvas (passes AA) |
| Hairline (`--border-hairline`) | `rgba(26, 23, 20, 0.16)` | Visible structural drafting lines |
| Single Accent (`--accent`) | `#9A3D21` | Kiln terracotta used solely for active index numbers and primary CTA |
| Accent Ink (`--ink-on-accent`) | `#F9F6F0` | `6.3:1` on accent |

## 5. Typographic and spatial posture

- **Display direction:** Literary high-contrast serif with expressive true italics for timber names and project titles, scaled up to `5.25rem` on desktop.
- **Body direction:** Clean neo-grotesk sans at `17px` (`1.62` line-height), capped at `58ch` for workshop essays.
- **Metadata direction:** Technical monospace (`12px`, `tabular-nums`, uppercase) for board-feet specs, timber species, joinery notes, and folio indices (`01` to `04`).
- **Spatial cadence:** Minimal top bar with studio mark + 3 links, asymmetrical split hero (headline left, tall `4:5` workshop plate right), horizontal manifesto strip, staggered two-column project showcase, full-width specification archive table with hover preview, quiet colophon footer.

## 6. Authentic artifact plan

- **Hero artifact:** Tall `4:5` natural-light joinery photograph framed with `1px` drafting ticks and live studio coordinates.
- **Content visuals:** Aspect-locked project plates (`16:10` and `4:5`), clean SVG joinery profile linework diagrams, real timber specification tables (species, dimensions, finish, year).
- **Interactive focal moment:** Archive index rows where hovering or focusing any commission previews its detail plate smoothly in a pinned right-hand frame.

## 7. Explicit rejection list (anti-cliche contract)

- No centered dark gradient hero with "Crafting Timeless Spaces" cliché copy.
- No 3-column icon-box cards explaining "Quality, Craftsmanship, Sustainability."
- No pill-shaped glassmorphic buttons or soft purple/blue shadows.
- No carousel sliders hiding project details; keep flagship work directly scannable on scroll.
- No rounded avatar testimonials; replace with attributed architect quotes styled as editorial pull-quotes.
