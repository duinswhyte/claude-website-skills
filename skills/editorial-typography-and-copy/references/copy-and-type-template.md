# Typography and Copy Spec Template

Populate this document from `SITE-BRIEF.md` before building layouts or writing markup.

---

## 1. Font system

| Role | Font family | Weights & styles | Source | Fallback stack |
|---|---|---|---|---|
| Display (`--font-display`) | `[Font Name]` | `[e.g., 400, 400i, 600]` | `[Google Fonts / Fontshare]` | `[serif / sans-serif]` |
| Body (`--font-body`) | `[Font Name]` | `[e.g., 400, 500]` | `[Google Fonts / Fontshare]` | `system-ui, sans-serif` |
| Metadata (`--font-mono`) | `[Font Name]` | `[e.g., 400, 500]` | `[Google Fonts / Fontshare]` | `ui-monospace, monospace` |

## 2. Fluid type ramp

| Token | Clamp / Size | Line-height | Tracking | Weight | Max measure / Notes |
|---|---|---|---|---|---|
| `--text-display` | `clamp(2.75rem, 6.5vw, 6.5rem)` | `0.96` | `-0.035em` | `[400/700]` | `text-wrap: balance` |
| `--text-h1` | `clamp(2.25rem, 4.5vw, 4.25rem)` | `1.04` | `-0.025em` | `[500/700]` | One per page |
| `--text-h2` | `clamp(1.625rem, 2.8vw, 2.75rem)` | `1.12` | `-0.02em` | `[500/600]` | Section headings |
| `--text-h3` | `clamp(1.25rem, 1.6vw, 1.625rem)` | `1.25` | `-0.01em` | `[500/600]` | Card / monograph titles |
| `--text-lead` | `clamp(1.125rem, 1.4vw, 1.375rem)` | `1.45` | `-0.005em` | `400` | `max-width: 48ch` |
| `--text-body` | `1.0625rem` (`17px`) | `1.62` | `0em` | `400` | `max-width: 62ch; text-wrap: pretty` |
| `--text-meta` | `0.75rem` (`12px`) | `1.4` | `0.08em` | `500` | Uppercase or `tabular-nums` |

## 3. Editorial voice rules

- **Tone in 3 adjectives:** [e.g., Measured, material-focused, unhurried]
- **Point of view:** [First-person plural ("we") | First-person singular ("I") | Third-person archival]
- **Forbidden vocabulary for this build:** [List 5+ clichés banned for this domain]

## 4. Complete copy deck

### Header navigation
- **Brand mark text:** [Studio / Person Name]
- **Nav items (3 to 5 max):** [Item 1] | [Item 2] | [Item 3] | [Item 4]
- **Optional status stamp:** [e.g., `PORTLAND, OR / EST. 2019` or `AVAILABLE Q2`]

### Section 01: Hero
- **Eyebrow / Stamp:** `[e.g., MONOGRAPH NO. 04 / ARCHITECTURAL MILLWORK]`
- **H1 Headline (3 to 10 words, mark any inline italic segment):** `[Headline with *italic emphasis*]`
- **Standfirst (14 to 24 words):** `[Specific, concrete summary of craft and audience]`
- **Primary CTA:** `[Specific directional action]`
- **Secondary link (optional):** `[Subordinate action]`

### Section 02: Selected works / Featured monographs
Repeat per item (3 to 5 items):
- **Index & Year:** `[01 / 2025]`
- **Title:** `[Project Name]`
- **Category / Medium tags:** `[Tag 1, Tag 2]`
- **Summary (1 to 2 sentences):** `[Problem solved + concrete material or digital artifact shipped]`
- **Caption / Plate alt note:** `[Descriptive image alt and optional Fig. caption]`

### Section 03: Practice / Editorial statement
- **Eyebrow:** `[02 / PRACTICE]`
- **Section Heading:** `[Heading]`
- **Prose (2 crisp paragraphs, <= 62ch):** `[Paragraph 1 + Paragraph 2]`
- **Structured index list (capabilities, clients, or exhibitions):**
  - `[Row 1]`
  - `[Row 2]`
  - `[Row 3]`

### Section 04: Archive / Index table (if applicable)
- **Column headers:** `[No. | Project | Discipline | Location | Year]`
- **Rows:** `[Real or domain-authentic rows]`

### Section 05: Invitation / Footer colophon
- **Closing Headline:** `[Direct invitation without hype]`
- **Primary Contact / Action:** `[hello@example.com or Brief CTA]`
- **Colophon details:** `[Address/timezone, social links, copyright]`
