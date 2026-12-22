# React and Tailwind Editorial Patterns

Using React, Next.js, or Tailwind CSS does not mean accepting generic rounded-card aesthetics. Map your `SITE-BRIEF.md` CSS custom properties straight into Tailwind theme variables and author components with deliberate editorial restraint.

---

## 1. Bridging tokens into Tailwind CSS

Keep semantic CSS variables in `globals.css` so light/dark surfaces, font pairings, and motion timings stay centralized:

```css
@import "tailwindcss";

:root {
  --bg-canvas: #f7f7f5;
  --bg-surface: #ecece8;
  --ink-primary: #111111;
  --ink-muted: #575753;
  --border-hairline: rgba(17, 17, 17, 0.14);
  --accent: #d9381e;
  --ease-editorial: cubic-bezier(0.16, 1, 0.3, 1);
}

@theme inline {
  --color-canvas: var(--bg-canvas);
  --color-surface: var(--bg-surface);
  --color-ink: var(--ink-primary);
  --color-muted: var(--ink-muted);
  --color-hairline: var(--border-hairline);
  --color-accent: var(--accent);

  --font-display: var(--font-display), Georgia, serif;
  --font-sans: var(--font-body), system-ui, sans-serif;
  --font-mono: var(--font-mono), ui-monospace, monospace;
}
```

### Avoiding default Tailwind slop
- Replace `bg-gray-50` / `bg-slate-900` with `bg-canvas` and `bg-surface`.
- Replace `rounded-2xl shadow-lg p-6` card clusters with `border-t border-hairline pt-6` or `bg-hairline gap-px` Swiss hairline cells.
- Use `leading-[0.96] tracking-[-0.03em] [text-wrap:balance]` on display headings instead of default `leading-tight`.

---

## 2. Reusable single-pass reveal hook (`useRevealOnce.ts`)

```tsx
"use client";

import { useEffect, useRef, useState } from "react";

export function useRevealOnce<T extends HTMLElement>() {
  const ref = useRef<T | null>(null);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const node = ref.current;
    if (!node) return;

    const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (prefersReduced || !("IntersectionObserver" in window)) {
      setVisible(true);
      return;
    }

    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setVisible(true);
          observer.disconnect();
        }
      },
      { threshold: 0.14 }
    );

    observer.observe(node);
    return () => observer.disconnect();
  }, []);

  return { ref, visible };
}
```

---

## 3. Sticky narrative project split component

```tsx
interface Plate {
  src: string;
  alt: string;
  caption: string;
  aspect: "aspect-[3/2]" | "aspect-[4/5]";
}

interface MonographProps {
  index: string;
  title: string;
  discipline: string;
  year: string;
  summary: string;
  plates: Plate[];
}

export function StickyMonograph({
  index,
  title,
  discipline,
  year,
  summary,
  plates,
}: MonographProps) {
  return (
    <article className="border-t border-hairline py-16 md:py-24">
      <div className="mx-auto grid max-w-[1440px] grid-cols-1 gap-10 px-5 md:grid-cols-12 md:px-10">
        <div className="md:col-span-5">
          <div className="md:sticky md:top-24 space-y-5">
            <div className="flex items-center justify-between border-b border-hairline pb-3 font-mono text-xs uppercase tracking-[0.08em] text-muted tabular-nums">
              <span>{index}</span>
              <span>{discipline} / {year}</span>
            </div>
            <h2 className="font-display text-[clamp(2rem,3.6vw,3.5rem)] leading-[1.02] tracking-[-0.025em] text-ink [text-wrap:balance]">
              {title}
            </h2>
            <p className="max-w-[44ch] text-base leading-relaxed text-muted [text-wrap:pretty]">
              {summary}
            </p>
          </div>
        </div>

        <div className="space-y-8 md:col-span-7">
          {plates.map((plate) => (
            <figure key={plate.src} className="space-y-2.5">
              <div className={`overflow-hidden bg-surface ${plate.aspect}`}>
                <img
                  src={plate.src}
                  alt={plate.alt}
                  loading="lazy"
                  className="h-full w-full object-cover transition-transform duration-700 ease-[cubic-bezier(0.16,1,0.3,1)] hover:scale-[1.03]"
                />
              </div>
              <figcaption className="font-mono text-xs uppercase tracking-[0.07em] text-muted">
                {plate.caption}
              </figcaption>
            </figure>
          ))}
        </div>
      </div>
    </article>
  );
}
```

---

## 4. Font optimization in Next.js App Router

Use `next/font/google` (or `next/font/local`) in `layout.tsx` and bind directly to CSS variables so fonts self-host with zero layout shift:

```tsx
import { Instrument_Serif, Plus_Jakarta_Sans, IBM_Plex_Mono } from "next/font/google";

const display = Instrument_Serif({
  subsets: ["latin"],
  weight: "400",
  style: ["normal", "italic"],
  variable: "--font-display",
});

const body = Plus_Jakarta_Sans({
  subsets: ["latin"],
  weight: ["400", "500"],
  variable: "--font-body",
});

const mono = IBM_Plex_Mono({
  subsets: ["latin"],
  weight: ["400", "500"],
  variable: "--font-mono",
});
```

Apply `${display.variable} ${body.variable} ${mono.variable}` on `<html>` so both Tailwind utilities and pure CSS rules consume the exact font definitions.
