# Browser QA Inspection Snippets

Run these snippets inside Browser DevTools or `page.evaluate(...)` in Playwright/Puppeteer to verify rendered DOM facts rather than guessing from source files.

---

## 1. Full DOM, font, media, and metadata smoke check

```javascript
(() => {
  const imgs = [...document.querySelectorAll("img")];
  const brokenImgs = imgs
    .filter((i) => !i.complete || i.naturalWidth === 0)
    .map((i) => i.getAttribute("src"));

  const missingAlt = imgs.filter((i) => !i.hasAttribute("alt")).length;

  const h1s = [...document.querySelectorAll("h1")];
  const headings = [...document.querySelectorAll("h1, h2, h3, h4, h5, h6")].map(
    (h) => parseInt(h.tagName[1], 10)
  );
  const skippedHeadings = headings.filter(
    (lvl, idx) => idx > 0 && lvl > headings[idx - 1] + 1
  );

  const loadedFonts = [...document.fonts]
    .filter((f) => f.status === "loaded")
    .map((f) => `${f.family} (${f.weight} ${f.style})`);

  const report = {
    lang: document.documentElement.lang || "MISSING",
    title: document.title || "MISSING",
    metaDescriptionLen:
      document.querySelector('meta[name="description"]')?.content?.length || 0,
    ogImage: !!document.querySelector('meta[property="og:image"]')?.content,
    favicon: !!document.querySelector('link[rel*="icon"]'),
    h1Count: h1s.length,
    h1Text: h1s[0]?.innerText?.trim() || "MISSING",
    skippedHeadingsCount: skippedHeadings.length,
    totalImages: imgs.length,
    brokenImages: brokenImgs,
    missingAltCount: missingAlt,
    loadedFonts: [...new Set(loadedFonts)],
  };

  console.log(JSON.stringify(report, null, 2));
  return report;
})();
```

---

## 2. Horizontal overflow and off-screen offender finder

Run at `375px`, `768px`, and `1440px` viewport widths:

```javascript
(() => {
  const vw = window.innerWidth;
  const docWidth = document.documentElement.scrollWidth;
  const offenders = [...document.querySelectorAll("*")]
    .filter((el) => {
      const rect = el.getBoundingClientRect();
      return rect.width > 0 && (rect.right > vw + 1 || rect.left < -1);
    })
    .slice(0, 15)
    .map((el) => ({
      tag: el.tagName.toLowerCase(),
      className: el.className,
      left: Math.round(el.getBoundingClientRect().left),
      right: Math.round(el.getBoundingClientRect().right),
      viewportWidth: vw,
    }));

  const out = { viewportWidth: vw, scrollWidth: docWidth, overflows: docWidth > vw, offenders };
  console.log(JSON.stringify(out, null, 2));
  return out;
})();
```

---

## 3. Stuck invisible reveal and touch-target audit

Scroll to the bottom of the page first, then run:

```javascript
(() => {
  const invisibleReveals = [...document.querySelectorAll("[data-reveal], .reveal-line")]
    .filter((el) => parseFloat(getComputedStyle(el).opacity) < 0.9)
    .map((el) => ({
      tag: el.tagName.toLowerCase(),
      text: el.innerText?.trim().slice(0, 50),
      opacity: getComputedStyle(el).opacity,
    }));

  const smallTargets = [...document.querySelectorAll("a, button")]
    .filter((el) => {
      const s = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      return s.display !== "none" && s.visibility !== "hidden" && r.width > 0 && (r.height < 44 && r.width < 44);
    })
    .map((el) => ({
      text: el.innerText?.trim().slice(0, 30) || el.getAttribute("aria-label"),
      width: Math.round(el.getBoundingClientRect().width),
      height: Math.round(el.getBoundingClientRect().height),
    }));

  const out = { stuckInvisibleCount: invisibleReveals.length, invisibleReveals, smallTargets };
  console.log(JSON.stringify(out, null, 2));
  return out;
})();
```

---

## 4. WCAG AA contrast calculator

Check every ink-on-canvas and ink-on-accent pair before shipping:

```javascript
function checkContrast(bgHex, fgHex) {
  const lum = (hex) =>
    [hex.slice(1, 3), hex.slice(3, 5), hex.slice(5, 7)]
      .map((h) => parseInt(h, 16) / 255)
      .map((v) => (v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4)))
      .reduce((acc, v, i) => acc + v * [0.2126, 0.7152, 0.0722][i], 0);

  const l1 = lum(bgHex);
  const l2 = lum(fgHex);
  const ratio = ((Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05)).toFixed(2);
  const num = parseFloat(ratio);
  return `${ratio}:1 (${num >= 4.5 ? "PASS AA normal" : num >= 3.0 ? "PASS AA large only" : "FAIL"})`;
}

// Example:
// checkContrast("#F4EFE6", "#5B5349");
```
