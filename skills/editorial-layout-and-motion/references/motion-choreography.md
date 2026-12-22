# Motion Choreography Guide

Motion in editorial and brand websites should feel physical, weighted, and deliberate, never hyperactive. All patterns below animate GPU-composited properties (`transform`, `opacity`, simple `clip-path`) and honor `prefers-reduced-motion`.

---

## 1. Easing and timing grammar

Define motion tokens in `:root` and reuse them everywhere:

```css
:root {
  --ease-editorial: cubic-bezier(0.16, 1, 0.3, 1);    /* fast attack, long silk settle */
  --ease-calm: cubic-bezier(0.22, 1, 0.36, 1);        /* unhurried gallery ease */
  --ease-mechanical: cubic-bezier(0.2, 0, 0, 1);      /* Swiss crisp snap */

  --dur-micro: 180ms;
  --dur-hover: 320ms;
  --dur-reveal: 650ms;
  --dur-plate: 850ms;
}
```

### Tempo guidelines by register
- **Swiss Editorial / Archival Index:** `--ease-mechanical`, `180ms` to `420ms`. Crisp, zero overshoot.
- **Tactile Paper / Warm Modernist:** `--ease-calm`, `450ms` to `750ms`. Smooth dissolves and subtle `16px` glides.
- **Dark Atmospheric / Kinetic Avant-Garde:** `--ease-editorial`, `600ms` to `900ms`. Dramatic masked headline entrances and smooth plate scale-settles.

---

## 2. Core choreography patterns

### Pattern A: Masked baseline headline reveal (Hero Load)
Wrapping each display line in an `overflow: hidden` mask lets words rise cleanly from an invisible baseline without bouncy vertical jumps:

```css
.reveal-mask {
  overflow: hidden;
  display: block;
}

.reveal-line {
  display: block;
  transform: translateY(108%);
  opacity: 0;
  animation: lineRise var(--dur-reveal) var(--ease-editorial) forwards;
  animation-delay: var(--delay, 0ms);
}

@keyframes lineRise {
  to {
    transform: translateY(0);
    opacity: 1;
  }
}
```

Stagger lines by `70ms` to `90ms` (`--delay: 0ms`, `80ms`, `160ms`). Keep hero total settle under `850ms` so visitors can read immediately.

### Pattern B: Scroll reveal (IntersectionObserver, single-pass)
Trigger subtle section entrances once (`unobserve` immediately after intersection) with restrained offset (`20px`, never `80px+`):

```css
[data-reveal] {
  opacity: 0;
  transform: translateY(20px);
  transition:
    opacity var(--dur-reveal) var(--ease-editorial),
    transform var(--dur-reveal) var(--ease-editorial);
}

[data-reveal="visible"] {
  opacity: 1;
  transform: translateY(0);
}
```

Fallback guard: never leave elements stuck at `opacity: 0` if JS fails. Add `.js-ready` to `<html>` synchronously in `<head>` and scope `[data-reveal]` opacity hiding to `.js-ready [data-reveal]`.

### Pattern C: Image curtain & hover frame zoom
Give photographic plates tactile weight on scroll reveal and subtle depth on hover:

```css
.plate-frame {
  overflow: hidden;
  background: var(--bg-surface);
}

.plate-frame img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  transform: scale(1.05);
  transition: transform var(--dur-plate) var(--ease-editorial);
}

.plate-frame[data-reveal="visible"] img {
  transform: scale(1);
}

.plate-link:hover .plate-frame img,
.plate-link:focus-visible .plate-frame img {
  transform: scale(1.03);
}
```

### Pattern D: Directional link underline sweep
Replace static underlined links with a directional hairline sweep that enters from left and exits right:

```css
.editorial-link {
  position: relative;
  display: inline-block;
  text-decoration: none;
}

.editorial-link::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -2px;
  width: 100%;
  height: 1px;
  background: currentColor;
  transform: scaleX(0);
  transform-origin: right center;
  transition: transform var(--dur-hover) var(--ease-editorial);
}

.editorial-link:hover::after,
.editorial-link:focus-visible::after {
  transform: scaleX(1);
  transform-origin: left center;
}
```

### Pattern E: Archive row hover preview swap
For interactive project index lists, keep a pinned preview container (`position: sticky` or fixed side frame) containing stacked images toggled via `opacity` + `transform: scale(1.02) -> scale(1)` when the user hovers or focuses any row. Using pre-rendered `<img>` layers inside one container prevents flickering network fetches on rapid hover.

---

## 3. Reduced motion contract (non-negotiable)

Always include this global safety rule in your base stylesheet:

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }

  .reveal-line,
  [data-reveal],
  .plate-frame img {
    opacity: 1 !important;
    transform: none !important;
  }
}
```

---

## 4. Performance rules

1. **Never animate layout properties** (`width`, `height`, `top`, `left`, `padding`, `margin`).
2. **Avoid simultaneous heavy SVG filters or large `backdrop-filter` blurs** over animated video or scrolled photography.
3. **Reserve `will-change: transform` sparingly** on active hero/marquee layers; do not apply it to 50 elements globally.
4. **Keep hover targets calm.** Clicking a moving card that jumps 12px away creates misclicks; keep card hover shifts subtle (`<= 3%` inner media scale or hairline border highlight).
