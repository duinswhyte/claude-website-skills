# Pre-Ship QA Report Template (`QA-REPORT.md`)

Record actual observed evidence from browser verification. If any runtime check could not run (for example, no live browser available), declare it explicitly rather than guessing.

---

## Build summary

- **Project / URL:** `[Name / localhost or staging URL]`
- **Date:** `[YYYY-MM-DD]`
- **Brief reference:** `[SITE-BRIEF.md or none]`
- **Viewports checked:** `[375x812 | 768x1024 | 1024x768 | 1440x900]`
- **Modes checked:** `[Reduced motion | Keyboard-only navigation]`

## Five-gate scorecard

| Gate | Status | Key observations |
|---|---|---|
| 1. Brief fidelity & anti-slop | `[PASS / FAIL]` | `[Palette ratio, rejection list compliance, copy tone]` |
| 2. Typography & WCAG AA contrast | `[PASS / FAIL]` | `[Loaded font families, H1 count, lowest measured ratio]` |
| 3. Responsive layout & mobile ergonomics | `[PASS / FAIL]` | `[Overflow check across viewports, sticky behavior, tap targets]` |
| 4. Motion, media, & visual stability | `[PASS / FAIL]` | `[Reveal completion, reduced-motion behavior, broken image count]` |
| 5. Accessibility & launch hygiene | `[PASS / FAIL]` | `[Tab flow, skip link, focus rings, meta tags, console errors]` |

## Launch blockers found and resolved

Repeat for each blocker fixed during QA:

- **Selector / location:** `[e.g., .hero-title at 375px]`
- **Symptom:** `[e.g., Horizontal overflow scrollWidth 412px > 375px]`
- **Fix applied:** `[e.g., Reduced clamp minimum from 3.5rem to 2.5rem]`
- **Re-verification:** `[Re-ran overflow snippet at 375px: scrollWidth === 375]`

## Remaining polish notes or unverified runtime gaps

- `[List minor non-blocking refinements or explicitly name any runtime check not executed]`
