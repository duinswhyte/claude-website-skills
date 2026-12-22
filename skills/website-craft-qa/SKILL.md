---
name: website-craft-qa
description: "Audit a built website across visual craft, brief fidelity, typography, contrast, layout responsiveness, 60fps motion, and accessibility before declaring it finished. Uses live browser inspection snippets and a five-gate rubric to catch overflow bugs, unloaded fonts, stuck invisible elements, and generic template drift. Use this skill whenever reviewing a finished build, inspecting a rendered localhost or staging URL, fixing visual polish issues, or running pre-launch QA. Triggers on QA website, audit design, check responsiveness, review built site, verify typography, contrast check, animation check, pre-launch check, test mobile layout, why does this look off. Also triggers proactively right after implementing HTML/CSS/React pages to verify nothing broke in the browser."
category: qa
catalog_summary: "Five-gate pre-ship audit for visual craft, typography, responsive layout, motion, and accessibility"
display_order: 1
---

# Website Craft QA

A website is not done when the code compiles; it is done when the rendered browser experience holds up at `375px` and `1440px`.

This skill verifies finished websites against `SITE-BRIEF.md`, `TYPE-AND-COPY.md`, and `LAYOUT-AND-MOTION.md`. It pairs a five-gate craft audit with zero-dependency browser console scripts to catch layout overflow, unloaded fonts, trapped invisible scroll elements, contrast failures, and accidental AI-template drift.

---

## When to use

- Immediately after completing a frontend build in `editorial-frontend-build`
- Reviewing a rendered local dev server, static preview, or live staging URL
- Diagnosing horizontal mobile scroll, broken sticky sections, clipped display headlines, or jerky animations
- Performing final accessibility, contrast, media, and copy hygiene verification before launch

## When NOT to use

- Defining aesthetic direction, palette, or rejection rules before building (use `editorial-direction`)
- Rewriting brand voice or choosing new font pairings from scratch (use `editorial-typography-and-copy`)
- Redesigning grid splits or motion choreography before implementation (use `editorial-layout-and-motion`)
- Building or refactoring frontend stylesheets and components (use `editorial-frontend-build`)

---

## Required inputs

- The rendered website URL or local HTML/dev server preview
- Access to browser dev tools or headless browser evaluation (Playwright, Puppeteer, or live Chromium console)
- Upstream specs (`SITE-BRIEF.md`, `TYPE-AND-COPY.md`, `LAYOUT-AND-MOTION.md`) if available, to verify brief fidelity

If no live browser environment is available, audit the source HTML/CSS/JS statically against [`references/craft-audit-checklist.md`](references/craft-audit-checklist.md) and clearly state which runtime checks (such as actual rendered overflow or font-face loading) remain unverified.

---

## The framework: 5 pre-ship craft gates

Every gate must pass before shipping. Never wave through visual polish defects as "minor."

### Gate 1: Brief fidelity and anti-slop check

Inspect the first screen and full scroll visually against `SITE-BRIEF.md`:

- Does the palette honor the 90/8/2 canvas-ink-accent discipline, or did generic utility grays and multi-stop gradients sneak in?
- Did every item on the brief's rejection list stay out (no 3-column icon-badge grids, no placeholder clichés, no soft floating card shadows)?
- Does the copy sound human and specific, with zero "Lorem ipsum," `[placeholder]`, or AI hype fillers?

### Gate 2: Typography and WCAG AA contrast

Run the typography and contrast snippets in [`references/browser-qa-snippets.md`](references/browser-qa-snippets.md):

- **Loaded fonts:** Confirm `document.fonts` reports every intended display, body, and mono weight as `loaded`, not falling back silently to `Arial` or `Times`.
- **Hierarchy & measure:** Strictly one `<h1>`, zero skipped heading levels, display type clearly dominant, and body paragraphs capped at `45ch` to `75ch`.
- **Contrast math:** Body text >= `4.5:1`; large display text (`24px+` or `18.66px+` bold) and UI borders/focus rings >= `3.0:1`. Test text sitting over photographic scrims at their lightest pixel.

### Gate 3: Responsive layout and mobile ergonomics

Inspect rendered frames at `375x812`, `768x1024`, `1024x768`, and `1440x900`:

- **Zero horizontal overflow:** Run the overflow snippet in [`references/browser-qa-snippets.md`](references/browser-qa-snippets.md) so `document.documentElement.scrollWidth <= window.innerWidth` at every breakpoint.
- **Sticky integrity:** Confirm `position: sticky` narrative splits actually stick on desktop (broken when an ancestor uses `overflow: hidden` instead of `overflow: clip`).
- **Touch targets:** Interactive links, buttons, and menu toggles measure at least `44x44` CSS pixels on touch widths with adequate spacing.

### Gate 4: Motion, media, and visual stability

Verify dynamic behavior does not degrade stability or accessibility:

- **No trapped invisible nodes:** Scroll through the full page and verify zero `[data-reveal]` blocks remain stuck at `opacity: 0`.
- **GPU-only motion:** Hover links, open drawers, and scroll sections to confirm crisp frame pacing with zero layout jitter.
- **Reduced motion:** Emulate `prefers-reduced-motion: reduce` in DevTools and confirm animations collapse cleanly with all text and plates immediately visible.
- **Media integrity:** Zero broken images (`naturalWidth > 0`), explicit aspect ratios or `width`/`height` attributes preventing layout shift, crisp SVGs.

### Gate 5: Accessibility and launch hygiene

Verify baseline structural integrity:

- Keyboard-navigate the entire page using `Tab`, `Shift+Tab`, `Enter`, and `Escape` alone. Confirm skip link works, mobile drawer traps/returns focus cleanly, and `:focus-visible` rings are clearly visible.
- Check `<html lang="...">`, unique `<title>`, `<meta name="description">`, Open Graph tags, favicon, `rel="noopener"` on external `target="_blank"` links, and zero browser console errors.

---

## Workflow

1. **Run automated browser snippets.** Open DevTools (or headless evaluation) and execute the inspection snippets in [`references/browser-qa-snippets.md`](references/browser-qa-snippets.md) at desktop (`1440px`) and mobile (`375px`).
2. **Walk all 5 gates in order.** Score every item in [`references/craft-audit-checklist.md`](references/craft-audit-checklist.md).
3. **Toggle `prefers-reduced-motion` and keyboard-only mode.** Confirm zero invisible sections and complete keyboard reachability.
4. **Fix Launch Blockers immediately.** Any broken image, horizontal mobile overflow, contrast failure under `4.5:1`, unloaded webfont, or stuck invisible element blocks completion.
5. **Emit `QA-REPORT.md`.** Summarize pass/fail findings, exact element selectors, and applied fixes using [`references/qa-report-template.md`](references/qa-report-template.md).

---

## Failure patterns

- **Desktop-only QA.** Checking only `1440px` hides overflowing `clamp()` headlines, clipped right edges, and inaccessible mobile drawers at `375px`.
- **Trusting source CSS without checking `document.fonts`.** A typo in a Google Fonts weight URL leaves the browser silently rendering system serif while CSS claims `"Instrument Serif"`.
- **Stuck scroll reveals near page bottom.** Tight `IntersectionObserver` thresholds (`0.5`) on tall sections prevent elements from ever revealing on short screens; keep threshold `<= 0.15`.
- **Visual-only skimming.** Looking at a screenshot misses missing `alt` attributes, absent `<title>`/`og:image`, skipped heading levels, and console JavaScript exceptions.
- **Unverified fixes.** Claiming an issue is fixed without re-running the overflow or contrast snippet afterward.

---

## Output format

Produce a concise sign-off report at `QA-REPORT.md` (or summarize inline with exact test evidence) structured from [`references/qa-report-template.md`](references/qa-report-template.md):

1. Viewports & Modes Tested (`375px`, `768px`, `1024px`, `1440px`, reduced-motion, keyboard-only)
2. Five-Gate Scorecard (Pass / Fail / Gap Noted per gate)
3. Launch Blockers Found & Fixed (selector, root cause, verification after fix)
4. Remaining Polish Notes & Unverified Runtime Gaps (if browser execution was unavailable)

---

## Reference files

- [`references/craft-audit-checklist.md`](references/craft-audit-checklist.md) - Line-by-line pre-ship checklist covering brief fidelity, typography, layout, motion, media, and accessibility.
- [`references/browser-qa-snippets.md`](references/browser-qa-snippets.md) - Copy-ready browser console and Playwright scripts for overflow, loaded fonts, contrast ratios, reveal states, and SEO/DOM hygiene.
- [`references/qa-report-template.md`](references/qa-report-template.md) - Fillable QA sign-off report template for tracking findings and fixes.
