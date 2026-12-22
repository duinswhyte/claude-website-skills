# CSS Tokens and Surface Craft

Use this stylesheet foundation to lock typography, chromatic restraint, spacing rhythm, and motion curves in one place. Populate variable values from `SITE-BRIEF.md` and `TYPE-AND-COPY.md`.

---

## 1. Core token layer (`tokens.css`)

```css
:root {
  /* Palette (90 / 8 / 2 rule) */
  --bg-canvas: #f4efe6;
  --bg-surface: #eae2d4;
  --ink-primary: #1a1714;
  --ink-muted: #5b5349;
  --border-hairline: rgba(26, 23, 20, 0.16);
  --accent: #9a3d21;
  --ink-on-accent: #f9f6f0;

  /* Typography families */
  --font-display: "Instrument Serif", Georgia, serif;
  --font-body: "Plus Jakarta Sans", system-ui, -apple-system, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;

  /* Fluid typographic scale */
  --text-display: clamp(2.85rem, 6.4vw + 0.5rem, 6.75rem);
  --text-h1: clamp(2.25rem, 4.4vw + 0.4rem, 4.25rem);
  --text-h2: clamp(1.625rem, 2.8vw + 0.3rem, 2.75rem);
  --text-h3: clamp(1.25rem, 1.5vw + 0.25rem, 1.625rem);
  --text-lead: clamp(1.125rem, 1.25vw + 0.25rem, 1.4rem);
  --text-body: 1.0625rem;
  --text-meta: 0.75rem;

  /* Grid & spacing */
  --container-max: 1440px;
  --gutter: clamp(1rem, 2vw, 2rem);
  --page-px: clamp(1.25rem, 4vw, 3.5rem);
  --section-py-lg: clamp(4.5rem, 9vw, 9rem);
  --section-py-md: clamp(3rem, 6vw, 5.5rem);

  /* Surface posture */
  --radius-frame: 0px;
  --radius-control: 2px;

  /* Motion grammar */
  --ease-editorial: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-calm: cubic-bezier(0.22, 1, 0.36, 1);
  --dur-micro: 180ms;
  --dur-hover: 320ms;
  --dur-reveal: 650ms;
  --dur-plate: 850ms;
}
```

---

## 2. Base reset, accessibility, and typography ergonomics

```css
*,
*::before,
*::after {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  background-color: var(--bg-canvas);
  color: var(--ink-primary);
  font-family: var(--font-body);
  font-size: var(--text-body);
  line-height: 1.62;
  overflow-x: clip;
  text-rendering: optimizeLegibility;
}

::selection {
  background: var(--accent);
  color: var(--ink-on-accent);
}

:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 3px;
}

.skip-link {
  position: absolute;
  top: -100px;
  left: var(--page-px);
  z-index: 100;
  background: var(--ink-primary);
  color: var(--bg-canvas);
  padding: 0.75rem 1.125rem;
  font-family: var(--font-mono);
  font-size: var(--text-meta);
  text-decoration: none;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.skip-link:focus {
  top: 1rem;
}

h1,
h2,
h3,
h4 {
  margin: 0;
  font-weight: 400;
  text-wrap: balance;
}

p {
  margin: 0;
  max-width: 62ch;
  text-wrap: pretty;
}

.meta-label {
  font-family: var(--font-mono);
  font-size: var(--text-meta);
  line-height: 1.4;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  font-variant-numeric: tabular-nums;
  color: var(--ink-muted);
}
```

---

## 3. Structural hairline grid and subtle paper texture

### Hairline grid container (no drop shadows)
Use a shared `1px` hairline border grid instead of floating cards:

```css
.hairline-grid {
  display: grid;
  gap: 1px;
  background-color: var(--border-hairline);
  border-top: 1px solid var(--border-hairline);
  border-bottom: 1px solid var(--border-hairline);
}

.hairline-cell {
  background-color: var(--bg-canvas);
  padding: clamp(1.5rem, 3vw, 2.75rem);
}
```

### Tactile paper grain (lightweight inline SVG overlay)
For Tactile Paper or Warm Modernist registers, add subtle texture (`opacity: 0.035`) with zero raster image requests:

```css
.paper-grain::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 90;
  opacity: 0.035;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
}
```

Keep opacity under `0.05` so text contrast stays crisp and unaffected.
