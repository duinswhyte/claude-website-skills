# Vanilla HTML, CSS, and JS Editorial Patterns

Copy-ready semantic patterns for bespoke static or lightweight multi-page sites. Adapt token names to match `tokens.css`.

---

## 1. Synchronous progressive enhancement head snippet

Place in `<head>` before stylesheets so content never hides permanently if JavaScript is disabled or slow:

```html
<script>
  document.documentElement.classList.add("js-ready");
</script>
```

---

## 2. Editorial header and accessible mobile drawer

```html
<header class="site-header">
  <div class="container header-inner">
    <a href="/" class="brand-mark">Kestrel Timberworks</a>

    <nav class="desktop-nav" aria-label="Primary">
      <a href="#work" class="editorial-link">Selected Work</a>
      <a href="#practice" class="editorial-link">Practice</a>
      <a href="#index" class="editorial-link">Index</a>
      <a href="#contact" class="editorial-link">Commission</a>
    </nav>

    <button
      type="button"
      class="menu-toggle meta-label"
      aria-expanded="false"
      aria-controls="mobile-drawer"
    >
      Menu
    </button>
  </div>

  <div id="mobile-drawer" class="mobile-drawer" hidden>
    <nav aria-label="Mobile navigation">
      <a href="#work">Selected Work</a>
      <a href="#practice">Practice</a>
      <a href="#index">Index</a>
      <a href="#contact">Commission</a>
    </nav>
  </div>
</header>
```

```css
.container {
  width: 100%;
  max-width: var(--container-max);
  margin-inline: auto;
  padding-inline: var(--page-px);
}

.site-header {
  position: sticky;
  top: 0;
  z-index: 40;
  background: color-mix(in srgb, var(--bg-canvas) 92%, transparent);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border-hairline);
}

.header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 4.5rem;
}

.brand-mark {
  font-family: var(--font-display);
  font-size: 1.375rem;
  color: var(--ink-primary);
  text-decoration: none;
  letter-spacing: -0.02em;
}

.desktop-nav {
  display: none;
  gap: 2rem;
}

.desktop-nav a {
  font-size: 0.9375rem;
  color: var(--ink-primary);
  padding-block: 0.5rem;
}

.menu-toggle {
  min-width: 44px;
  min-height: 44px;
  border: 1px solid var(--border-hairline);
  background: transparent;
  padding: 0 0.875rem;
  cursor: pointer;
}

.mobile-drawer {
  border-top: 1px solid var(--border-hairline);
  background: var(--bg-canvas);
  padding: 1.5rem var(--page-px) 2.5rem;
}

.mobile-drawer nav {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.mobile-drawer a {
  font-family: var(--font-display);
  font-size: 2rem;
  line-height: 1.3;
  color: var(--ink-primary);
  text-decoration: none;
  padding: 0.5rem 0;
  border-bottom: 1px solid var(--border-hairline);
}

@media (min-width: 768px) {
  .desktop-nav {
    display: flex;
  }
  .menu-toggle,
  .mobile-drawer {
    display: none !important;
  }
}
```

---

## 3. Asymmetric split hero with baseline mask animation

```html
<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="meta-label">Folio 04 / Portland, Oregon</p>

      <h1 class="hero-title">
        <span class="reveal-mask"><span class="reveal-line" style="--delay: 40ms">Solid timber joinery</span></span>
        <span class="reveal-mask"><span class="reveal-line" style="--delay: 120ms">for <em>quiet</em> architecture.</span></span>
      </h1>

      <div class="hero-footer">
        <p class="hero-standfirst">
          Bespoke tables, cabinetry, and architectural millwork milled from salvaged Oregon white oak and Douglas fir.
        </p>
        <a href="#work" class="btn-editorial">Explore 2026 commissions</a>
      </div>
    </div>

    <figure class="hero-plate">
      <div class="plate-frame" data-reveal="visible">
        <img
          src="assets/hero-joinery.jpg"
          alt="Hand-fitted Oregon white oak dining table inside a daylight studio"
          width="1000"
          height="1250"
        />
      </div>
      <figcaption class="meta-label">Fig. 01: Willamette Residence, hand-rubbed oil finish</figcaption>
    </figure>
  </div>
</section>
```

```css
.hero {
  padding-block: clamp(2rem, 5vw, 4rem) var(--section-py-lg);
  border-bottom: 1px solid var(--border-hairline);
}

.hero-grid {
  display: grid;
  gap: clamp(2rem, 4vw, 3.5rem);
  grid-template-columns: 1fr;
}

.hero-copy {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 2.5rem;
}

.hero-title {
  font-family: var(--font-display);
  font-size: var(--text-display);
  line-height: 0.95;
  letter-spacing: -0.03em;
}

.hero-title em {
  font-style: italic;
  color: var(--accent);
}

.hero-standfirst {
  font-size: var(--text-lead);
  line-height: 1.48;
  color: var(--ink-muted);
  margin-bottom: 1.75rem;
}

.btn-editorial {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 0.75rem 1.5rem;
  background: var(--ink-primary);
  color: var(--bg-canvas);
  text-decoration: none;
  font-family: var(--font-mono);
  font-size: var(--text-meta);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  border-radius: var(--radius-control);
  transition: background-color var(--dur-hover) var(--ease-editorial);
}

.btn-editorial:hover {
  background: var(--accent);
  color: var(--ink-on-accent);
}

.hero-plate {
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.hero-plate .plate-frame {
  aspect-ratio: 4 / 5;
}

@media (min-width: 960px) {
  .hero-grid {
    grid-template-columns: repeat(12, 1fr);
    align-items: stretch;
  }
  .hero-copy {
    grid-column: 1 / 8;
    padding-block: 1rem;
  }
  .hero-plate {
    grid-column: 8 / 13;
  }
}
```

---

## 4. Archive index with hover and keyboard preview (`motion.js`)

```html
<section id="index" class="archive-section">
  <div class="container archive-layout">
    <div class="archive-list">
      <div class="archive-head meta-label">
        <span>No.</span><span>Project</span><span>Material</span><span>Year</span>
      </div>

      <button type="button" class="archive-row" data-preview="p1">
        <span class="meta-label">01</span>
        <span class="archive-title">Willamette Pavilion</span>
        <span class="meta-label">White Oak</span>
        <span class="meta-label">2025</span>
      </button>

      <button type="button" class="archive-row" data-preview="p2">
        <span class="meta-label">02</span>
        <span class="archive-title">Astoria Listening Room</span>
        <span class="meta-label">Smoked Cedar</span>
        <span class="meta-label">2024</span>
      </button>
    </div>

    <div class="archive-preview" aria-hidden="true">
      <img src="assets/p1.jpg" alt="" class="is-active" data-preview-img="p1" />
      <img src="assets/p2.jpg" alt="" data-preview-img="p2" />
    </div>
  </div>
</section>
```

```javascript
(() => {
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Single-pass scroll reveals
  const revealNodes = document.querySelectorAll("[data-reveal]:not([data-reveal='visible'])");
  if (reducedMotion || !("IntersectionObserver" in window)) {
    revealNodes.forEach((el) => el.setAttribute("data-reveal", "visible"));
  } else {
    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.setAttribute("data-reveal", "visible");
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.14 }
    );
    revealNodes.forEach((el) => observer.observe(el));
  }

  // Mobile menu drawer
  const toggle = document.querySelector(".menu-toggle");
  const drawer = document.getElementById("mobile-drawer");
  if (toggle && drawer) {
    const closeDrawer = () => {
      toggle.setAttribute("aria-expanded", "false");
      drawer.hidden = true;
    };
    toggle.addEventListener("click", () => {
      const expanded = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!expanded));
      drawer.hidden = expanded;
    });
    drawer.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeDrawer));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !drawer.hidden) {
        closeDrawer();
        toggle.focus();
      }
    });
  }

  // Archive preview switcher (hover + keyboard focus)
  const rows = document.querySelectorAll(".archive-row[data-preview]");
  const previews = document.querySelectorAll("[data-preview-img]");
  const activatePreview = (id) => {
    previews.forEach((img) => {
      img.classList.toggle("is-active", img.getAttribute("data-preview-img") === id);
    });
  };
  rows.forEach((row) => {
    const id = row.getAttribute("data-preview");
    row.addEventListener("mouseenter", () => activatePreview(id));
    row.addEventListener("focus", () => activatePreview(id));
  });
})();
```
