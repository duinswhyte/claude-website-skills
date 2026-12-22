# Editorial Website Skills for Claude

**A focused bundle of [Claude Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) built to help Claude design and ship high-craft editorial, brand, and portfolio websites with strong typography, layout originality, and choreographed motion.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/Skills-5-blue.svg)](#the-5-skill-bundle)
[![Made for Claude](https://img.shields.io/badge/Made%20for-Claude-orange.svg)](https://claude.ai)

<!-- COUNT_INTRO:START -->
> 5 composable Claude Skills for building high-craft editorial, brand, and portfolio websites centered on typography, layout originality, and choreographed motion.
<!-- COUNT_INTRO:END -->

---

## Table of contents

- [Why this bundle exists](#why-this-bundle-exists)
- [Install in Claude Code](#install-in-claude-code)
- [Install in Claude.ai](#install-in-claudeai)
- [How the skills compose](#how-the-skills-compose)
- [Example prompts](#example-prompts)
<!-- COUNT_TOC:START -->
- [The 5-skill bundle](#the-5-skill-bundle)
<!-- COUNT_TOC:END -->
- [Authoring and validation](#authoring-and-validation)
- [License](#license)

---

## Why this bundle exists

Out of the box, AI-generated websites often converge on the same template: centered SaaS heroes, generic sans-serif defaults, glowing gradient blobs, symmetric three-card grids, and bland marketing copy.

This repository packages a disciplined creative workflow into modular `SKILL.md` files and practical references:

<!-- COUNT_WHATYOUGET:START -->
- **5 skills** across 4 lifecycle stages, each with a complete `SKILL.md` and runnable references
- **15 reference files** (aesthetic registers, curated font pairings, layout topologies, motion curves, CSS/HTML/React patterns, and QA scripts)
<!-- COUNT_WHATYOUGET:END -->
- **Anti-template by design.** Locks aesthetic register, 90/8/2 palette contrast, and explicit rejection rules before any markup is written.
- **Typography and layout first.** Treats fluid `clamp()` display typography, authored copy, asymmetric editorial grids, and GPU-only motion as first-class architecture.
- **Stack-agnostic core, copy-ready references.** `SKILL.md` files hold timeless design judgment while `references/` provide concrete CSS tokens, vanilla HTML/CSS/JS patterns, React/Tailwind bridges, and browser QA scripts.

---

## Install in Claude Code

### Option 1: Plugin marketplace (recommended)

```bash
/plugin marketplace add duinswhyte/claude-website-skills
/plugin install editorial-web-skills@editorial-web
```

### Option 2: Direct copy (user-level or project-level)

```bash
# User-level (available across all projects)
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/

# Project-level (this project only)
mkdir -p .claude/skills
cp -r path/to/claude-website-skills/skills/* .claude/skills/
```

Restart Claude Code after copying. Skills load automatically on demand based on your prompt.

---

## Install in Claude.ai

Package every skill folder into a clean `.zip` archive ready for **Settings -> Capabilities -> Skills**:

```bash
python3 scripts/package_skills.py
```

Upload any generated zip from `dist/claude-ai/` and enable it in your Claude.ai settings.

---

## How the skills compose

Each skill works standalone for targeted tasks or chains in sequence for a complete website build:

```text
editorial-direction (SITE-BRIEF.md)
  ├── editorial-typography-and-copy (TYPE-AND-COPY.md)
  └── editorial-layout-and-motion (LAYOUT-AND-MOTION.md)
        ↓
editorial-frontend-build (semantic HTML / CSS / React / Tailwind)
        ↓
website-craft-qa (QA-REPORT.md + live browser audit)
```

---

## Example prompts

Once installed, trigger individual capabilities or the full chain naturally:

- *"Create a creative direction brief for an independent ceramic studio portfolio in Kyoto."* -> triggers `editorial-direction`
- *"Pick expressive Google Fonts and rewrite my homepage copy so it does not sound like generic AI SaaS."* -> triggers `editorial-typography-and-copy`
- *"Replace this centered three-card section with an asymmetric editorial layout and smooth scroll reveals."* -> triggers `editorial-layout-and-motion`
- *"Build out this brief in semantic HTML, custom CSS tokens, and accessible vanilla JS."* -> triggers `editorial-frontend-build`
- *"Audit this finished page at 375px and 1440px for typography, contrast, overflow, and reduced motion."* -> triggers `website-craft-qa`
- *"Design and build an editorial flagship website for my architecture practice from scratch."* -> chains all stages end-to-end.

---

<!-- COUNT_CATALOG_HEADER:START -->
## The 5-skill bundle
<!-- COUNT_CATALOG_HEADER:END -->

<!-- COUNT_CATALOG_INTRO:START -->
All 5 skills work standalone or chain end-to-end from blank brief to verified launch.
<!-- COUNT_CATALOG_INTRO:END -->

<!-- CATALOG:START -->
### Creative direction (1)

Set aesthetic posture, visual grammar, chromatic architecture, and anti-cliche boundaries before building.

| Skill | What it covers |
|---|---|
| [`editorial-direction`](skills/editorial-direction/SKILL.md) | Visual direction, aesthetic registers, palette discipline, and anti-cliche website briefs |

### Typography, layout, and copy (2)

Expressive type hierarchy, authored editorial voice, asymmetric spatial compositions, and GPU-friendly motion.

| Skill | What it covers |
|---|---|
| [`editorial-typography-and-copy`](skills/editorial-typography-and-copy/SKILL.md) | Expressive web font pairings, fluid type scales, optical spacing, and human editorial copy |
| [`editorial-layout-and-motion`](skills/editorial-layout-and-motion/SKILL.md) | Asymmetric editorial grid topologies, spatial pacing, and GPU-smooth motion choreography |

### Frontend implementation (1)

Translate creative direction, typography, layout, and motion specs into semantic, responsive production code.

| Skill | What it covers |
|---|---|
| [`editorial-frontend-build`](skills/editorial-frontend-build/SKILL.md) | Semantic HTML/CSS, token architecture, accessible interactions, and framework patterns |

### Quality assurance (1)

Verify visual craft, typographic integrity, 60fps motion, responsiveness, and accessibility before shipping.

| Skill | What it covers |
|---|---|
| [`website-craft-qa`](skills/website-craft-qa/SKILL.md) | Five-gate pre-ship audit for visual craft, typography, responsive layout, motion, and accessibility |
<!-- CATALOG:END -->

---

## Authoring and validation

Follow [SKILL_AUTHORING.md](SKILL_AUTHORING.md) when extending or editing skills. After any change, regenerate `README.md` metadata and run the linter:

```bash
python3 scripts/generate_readme_catalog.py --write
python3 .github/scripts/lint_skills.py
python3 scripts/package_skills.py
```

---

## License

MIT. See [LICENSE](LICENSE).
