# Skill Authoring Guide

Every skill in this repository follows one structure, one voice, and one quality bar. Uniformity keeps the bundle predictable when Claude loads one skill standalone or chains all five across a full website build.

---

## File structure

```text
skills/
  skill-name/
    SKILL.md              (required)
    references/           (required)
      [topic]-guide.md    (deep methodology, patterns, or code references)
      [noun]-template.md  (fillable spec or template)
      [noun]-checklist.md (runnable verification checklist)
      example-[case].md   (worked example)
```

Skill folder names are lowercase and hyphenated (`editorial-direction`, `website-craft-qa`).

---

## SKILL.md structure

Every `SKILL.md` uses the exact eight canonical sections below, in this exact order. Each header MUST start with the canonical title and MAY append a colon-suffix label (for example, `## The framework: 5 pillars`).

```markdown
---
name: skill-name
description: "2 to 4 sentences under 1024 characters with explicit triggers and an Also triggers when clause."
category: direction
catalog_summary: "One-line catalog summary under 140 characters with no trailing period"
display_order: 1
---

# Skill Name

[One-sentence purpose statement in plain language.]

---

## When to use

- [Situation 1]
- [Situation 2]

## When NOT to use

- [Out-of-scope situation, pointing to the sibling skill that owns it]

---

## Required inputs

- [What Claude needs before producing output, or how to elicit defaults]

---

## The framework

[The durable craft methodology, dimensions, physics rules, or architecture.]

---

## Workflow

1. [Step 1]
2. [Step 2]

---

## Failure patterns

- **[Pattern name].** [Specific bad habit or anti-pattern to catch and reject.]

---

## Output format

[Concrete deliverables, file names, and handoff structure.]

---

## Reference files

- [`references/file.md`](references/file.md) - [What it contains and when to read it.]
```

Teaching skills may optionally place `## Deep dive: [topic]` between `## Workflow` and `## Failure patterns`. Keep `SKILL.md` under 300 lines (soft cap 400, hard cap 500) and move dense font tables, CSS/JS patterns, and long checklists into `references/`.

---

## Frontmatter fields

| Field | Type | Rules |
|---|---|---|
| `name` | string | Must match the skill folder name exactly. |
| `description` | string | 2 to 4 sentences, 80 to 1024 characters. Names the deliverable, states when to use it, lists trigger phrases, and includes an "Also triggers when..." clause. |
| `category` | string | One of: `direction`, `design-and-copy`, `build`, `qa`. |
| `catalog_summary` | string | Under 140 characters, no trailing period. |
| `display_order` | integer | Position within the category (smallest first). |

After editing frontmatter or adding a skill, run:

```bash
python3 scripts/generate_readme_catalog.py --write
python3 .github/scripts/lint_skills.py
```

---

## Voice and style rules

- **Punchy short sentences.** Default to declarative prose.
- **No em dashes.** Never use U+2014 anywhere in tracked Markdown. Use periods, colons, parentheses, or commas.
- **Direct address.** Address the reader as "you" and the end user as "the user."
- **No filler hype.** Cut words like "leverage," "synergy," "best-in-class," "cutting-edge," or "elevate."
- **Methodology in `SKILL.md`, concrete code in `references/`.** Keep `SKILL.md` focused on durable craft decisions and put stack-specific CSS, Tailwind, or React implementations into `references/` so Claude has both timeless judgment and copy-ready execution patterns.
