# Curated Web Font Pairings Library

Every pairing below uses reliable, free web fonts (Google Fonts or Fontshare) chosen for strong typographic silhouette, crisp kerning, and genuine personality. Never load all weights blindly; import only the weights listed.

---

## 1. Swiss Editorial pairings

### Pairing A: Precision Studio (Modernist Neo-Grotesk + Mono)
- **Display:** `Plus Jakarta Sans` or `DM Sans` (600, 700) OR `Syne` (700) for sharper architectural angles
- **Body:** `DM Sans` (400, 500)
- **Metadata / Index:** `JetBrains Mono` (400, 500)
- **Display specs:** tracking `-0.035em`, line-height `0.98`, `text-wrap: balance`
- **Fallback stack:** `system-ui, -apple-system, sans-serif` / `ui-monospace, monospace`

### Pairing B: High-Contrast Swiss Serif + Technical Sans
- **Display:** `Instrument Serif` (400 regular + 400 italic)
- **Body:** `Inter` or `Manrope` (400, 500)
- **Metadata / Index:** `IBM Plex Mono` (400, 500)
- **Display specs:** tracking `-0.025em`, line-height `0.95`. Pair upright grotesk words with `Instrument Serif` italic phrases inside display lockups.

---

## 2. Tactile Paper pairings

### Pairing A: Literary Monograph
- **Display:** `Cormorant Garamond` (400, 500, 400 italic, 500 italic) or `Newsreader` (optical sizing, 400, 400 italic, 500)
- **Body:** `Newsreader` (400, 400 italic) or `Source Sans 3` (400, 500)
- **Metadata / Colophon:** `IBM Plex Mono` (400)
- **Display specs:** tracking `-0.02em`, line-height `1.02`. Set `font-variant-ligatures: common-ligatures;` for authentic book texture.

### Pairing B: Warm Contemporary Atelier
- **Display:** `Fraunces` (softness axis `SOFT 50`, weights 400, 600, italic 400)
- **Body:** `Plus Jakarta Sans` or `Work Sans` (400, 500)
- **Metadata:** `Space Mono` (400)
- **Display specs:** tracking `-0.025em`, line-height `1.04`.

---

## 3. Dark Atmospheric pairings

### Pairing A: Cinema & Sound
- **Display:** `Syne` (600, 700, 800) or `Bodoni Moda` (400, 600, 400 italic)
- **Body:** `Manrope` (400, 500)
- **Metadata / Timecodes:** `JetBrains Mono` (400)
- **Display specs:** tracking `-0.03em` (Syne) or `-0.02em` (Bodoni Moda), line-height `0.96`. On dark backgrounds, soften pure `#FFFFFF` body text slightly to `#E8E6E1` and use `#F3F1EC` for headings to reduce halation glare.

### Pairing B: Sculptural Hardware & Design
- **Display:** `Space Grotesk` (500, 700) combined with `Cormorant Garamond` italic accents
- **Body:** `Inter` or `IBM Plex Sans` (400, 500)
- **Metadata:** `IBM Plex Mono` (400)

---

## 4. Kinetic Avant-Garde pairings

### Pairing A: Expressive Agency
- **Display:** `Bricolage Grotesque` (600, 700, 800) or `Unbounded` (500, 700)
- **Body:** `Instrument Sans` or `DM Sans` (400, 500)
- **Metadata:** `Space Mono` (400, 700)
- **Display specs:** tracking `-0.04em`, line-height `0.90` to `0.96`. Ideal for `8vw` to `12vw` full-width display statements.

### Pairing B: Bold Editorial Clash
- **Display:** `Playfair Display` (600, 700, 600 italic) or `DM Serif Display` (400, 400 italic)
- **Body:** `Space Grotesk` (400, 500)
- **Metadata:** `JetBrains Mono` (400)

---

## 5. Archival Index pairings

### Pairing A: Catalog & Gallery System
- **Display:** `Archivo` or `IBM Plex Sans` (500, 600)
- **Body:** `IBM Plex Sans` (400, 500)
- **Metadata / Table columns:** `IBM Plex Mono` (400, 500) with `font-variant-numeric: tabular-nums;`
- **Specs:** Minimal scale jump between table rows (`15px`) and section markers (`12px` mono), paired with one bold `clamp(2.5rem, 5vw, 4.75rem)` opening title.

---

## 6. Warm Modernist pairings

### Pairing A: Architectural & Interiors
- **Display:** `Libre Baskerville` (400, 400 italic) or `Lora` (500, 500 italic)
- **Body:** `Plus Jakarta Sans` or `Outfit` (400, 500)
- **Metadata:** `DM Mono` (400)
- **Display specs:** tracking `-0.02em`, line-height `1.08`.

---

## Universal optical rules

1. **Tracking scales inversely with font size.** `12px` uppercase labels need `+0.08em`; `17px` body needs `0em`; `72px` headlines need `-0.03em` to `-0.04em`.
2. **Never use simulated bold or italics.** Load the true italic font file and exact numeric weights (`400`, `500`, `600`, `700`) so browsers never synthesize blurry outlines.
3. **Cap prose width.** Set `max-width: 62ch` on multi-sentence paragraphs and `max-width: 18ch` to `24ch` on hero display headlines so line breaks read purposefully.
4. **Always pair `font-display: swap`.** Include fallback fonts with comparable proportions to minimize layout jump while webfonts load.
