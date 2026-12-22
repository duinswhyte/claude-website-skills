# Site Creative Direction Brief Template

Copy and populate this template into `SITE-BRIEF.md` before designing typography, layouts, or components. Every blank represents a decision that prevents generic output downstream.

---

## 1. Project premise and audience

- **Project / brand name:** [Name]
- **What it is:** [One sentence describing the creator, studio, brand, or publication]
- **Primary reader:** [Who visits and what judgment they are making in 10 seconds]
- **Primary goal:** [Single desired action: explore selected works, commission a project, read essays, purchase flagship edition]

## 2. Visual thesis and creative tension

- **Visual thesis (one sentence):** [Physical or editorial metaphor connecting subject matter to web form]
- **Deliberate tension:** [Tension A] vs. [Tension B] (e.g., "Dense index tables vs. expansive full-bleed photography")

## 3. Aesthetic register and motion tempo

- **Primary register:** [Swiss Editorial | Tactile Paper | Dark Atmospheric | Kinetic Avant-Garde | Archival Index | Warm Modernist]
- **Corner posture:** [Sharp 0px | Technical 2-4px | Architectural 8-12px]
- **Surface depth rule:** [Hairline 1px borders and tonal shifts | Borderless gallery plates] (avoid heavy drop shadows)
- **Motion character:** [Tempo in ms, primary easing curve, and mood: crisp mechanical / calm editorial / kinetic mask]

## 4. Chromatic tokens (90 / 8 / 2 rule)

Verify every foreground/background pair passes WCAG AA (`4.5:1` body text, `3:1` large display).

| Role | Hex / RGBA | Contrast note |
|---|---|---|
| Canvas (`--bg-canvas`) | `[#XXXXXX]` | Base page surface (90% visual weight) |
| Surface Alt (`--bg-surface`) | `[#XXXXXX]` | Subtle band shift or hover panel |
| Primary Ink (`--ink-primary`) | `[#XXXXXX]` | `[X.X:1]` on canvas |
| Muted Ink (`--ink-muted`) | `[#XXXXXX]` | `[X.X:1]` on canvas (>= 4.5:1) |
| Hairline (`--border-hairline`) | `[rgba(...)]` | Structural rules, zero heavy shadows |
| Single Accent (`--accent`) | `[#XXXXXX]` | Used strictly for focal marks and primary actions (2% weight) |
| Accent Ink (`--ink-on-accent`) | `[#XXXXXX]` | `[X.X:1]` on accent |

## 5. Typographic and spatial posture

- **Display direction:** [e.g., High-contrast editorial serif, tight leading 0.96, large viewport scale]
- **Body direction:** [e.g., Clean grotesque sans at 17px, 55-65ch prose measure]
- **Metadata direction:** [e.g., Tabular uppercase mono for dates, project numbers, and index coordinates]
- **Spatial cadence:** [e.g., Minimal single-line header, monumental typographic hero, staggered 2-column selected works, archive table, statement footer]

## 6. Authentic artifact plan

What real or crafted visual elements carry the site (never generic stock blobs):

- **Hero artifact:** [e.g., Full-bleed architectural plate, typographic specimen, interactive index]
- **Content visuals:** [e.g., Aspect-locked 4:5 and 16:10 plates, SVG architectural wordmark, structured project metadata]
- **Interactive focal moment:** [One memorable detail: hover image preview on index rows, sticky chapter reveal, filterable gallery]

## 7. Explicit rejection list (anti-cliche contract)

List 4 to 6 generic patterns explicitly forbidden from this site:

- [No centered gradient-mesh hero with dual rounded-pill SaaS buttons]
- [No uniform 3-column feature cards with circular icon badges]
- [No placeholder filler copy or corporate hype adjectives]
- [No unprompted dark-mode toggle or floating cookie/chat clutter]
- [Add project-specific ban]
