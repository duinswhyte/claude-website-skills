# Editorial Layout Topologies

Select distinct section blueprints from this library so consecutive sections vary in rhythm, density, and visual weight. Every pattern uses a 12-column desktop grid (`gap: clamp(1rem, 2vw, 2rem)`) that collapses cleanly to 1 or 2 columns on mobile.

---

## 1. Hero topologies (pick one)

### A. Asymmetric Split + Tall Plate
- **Desktop geometry:** Columns 1-6 hold metadata stamp at top, monumental H1 spanning slightly past center or tight left, standfirst + single directional CTA pinned near bottom; Columns 8-12 hold a tall `4:5` hero photograph or specimen frame extending full viewport height.
- **Why it works:** Balances typographic authority on the left with immediate tactile atmosphere on the right.
- **Mobile (`< 768px`):** Headline and primary CTA appear first above a `4:3` or `4:5` plate so the user grasps the proposition before scrolling.

### B. Monumental Poster + Ledger Rail
- **Desktop geometry:** Full-width `12`-column display headline (`clamp(3.25rem, 8.5vw, 8.5rem)`) occupying the upper 55 percent of the fold, separated by a `1px` hairline rule from a 3-part lower ledger (`Col 1-4` studio coordinates/availability, `Col 5-9` standfirst prose, `Col 10-12` primary CTA + downward index cue).
- **Why it works:** Commands instant typographic presence without needing a decorative hero image. Works remarkably well for Swiss Editorial and Kinetic Avant-Garde sites.

### C. Editorial Broadsheet Masthead
- **Desktop geometry:** Top masthead rule displaying issue number, date/year, and location; centered oversized wordmark or thesis; below the hairline, a 12-column uneven split (`Col 1-3` table of contents rail, `Col 4-9` lead essay/plate, `Col 10-12` secondary studio note).
- **Why it works:** Feels immediately like an independent print publication or cultural monograph.

### D. Dark Cinema Stage
- **Desktop geometry:** Full-bleed `100svh` visual canvas (`16:9` film still, looping quiet video, or high-res installation plate) darkened with a bottom-up atmospheric scrim. Minimal top nav floats cleanly; H1, year/medium stamp, and watch/explore trigger anchor bottom-left (`Col 1-7`).
- **Why it works:** Maximum emotional immersion with zero competing UI chrome.

---

## 2. Work showcase topologies

### A. Staggered Offset Monographs
- Pair two asymmetric projects per row (`Col 1-7` landscape `16:10` plate + caption, `Col 9-12` vertical `4:5` plate shifted downward by `12vh`).
- Alternate which side holds the wide frame on subsequent rows so the scroll path forms a natural editorial zig-zag.

### B. Sticky Narrative Split
- Left `5` columns sit inside `position: sticky; top: 6rem;` holding project index (`01 / 04`), title, material specs, and concise story.
- Right `7` columns scroll smoothly through 2 to 4 large visual plates (`3:2` and `4:5`) separated by `2rem` gaps.
- **Mobile:** Unstick left column; render project header first, followed by plates in natural flow.

### C. Interactive Archival Index Table
- Full-width rows separated by `1px` hairlines (`Index #` | `Project Title` | `Discipline` | `Year` | `Arrow`).
- On desktop hover or keyboard `:focus-visible`, a pinned floating or side-rail `4:5` preview plate crossfades smoothly to the focused project without shifting table layout.
- On mobile, tapping a row navigates cleanly or expands an inline accordion preview.

### D. Swiss Hairline Grid (Asymmetric Bento)
- A closed `1px`-bordered grid container where internal cells share crisp single-pixel dividers (`gap: 1px; background: var(--border-hairline);` with cells painted `var(--bg-canvas)`).
- Vary cell spans intentionally (`7 + 5`, `4 + 4 + 4`, `8 + 4`) combining oversized numeral KPIs, SVG diagrams, and crisp cropped media.

---

## 3. Practice, statement, and social proof topologies

- **Editorial Manifesto Band:** `Col 1-3` sticky or aligned section label (`02 / PRACTICE`), `Col 5-11` large lead paragraph (`clamp(1.375rem, 2.4vw, 2.125rem)`) followed by two crisp `30ch` columns of practical detail.
- **Attributed Pull-Quote (No Avatar Cards):** Oversized single quote inside `Col 3-10`, flanked by thin top/bottom rules and right-aligned attribution (`Name, Principal at Firm (Project, 2025)`).
- **Collaborator Ledger:** Clean 4-column typographic roster (`Client / Sector / Year`) rather than stretched greyscale logo walls.

---

## 4. Footer topologies

- **Monumental Statement + Colophon:** Top half holds a large typographic invitation + direct email link (`clamp(2rem, 4.5vw, 4.25rem)`) that sweeps an underline on hover. Bottom `1px`-ruled colophon bar carries studio address, timezone/live clock or status, concise nav anchors, and copyright.
- **Minimal Studio Ledger:** Single structured grid row (`Col 1-4` studio mark + short blurb, `Col 5-7` navigation, `Col 8-10` channels, `Col 11-12` back-to-top trigger). Never cram 5 newsletter forms and 40 SEO links into a craft footer.
