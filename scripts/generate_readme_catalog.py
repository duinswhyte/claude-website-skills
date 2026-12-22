#!/usr/bin/env python3
"""Generate README.md catalog content from skill folder metadata.

Walks ``skills/`` and parses each ``SKILL.md`` frontmatter for the fields
``name``, ``description``, ``category``, ``catalog_summary``, and
``display_order``. Keeps README counts and tables synchronized.

Two operating modes:

    --check  Exit 0 if README is in sync with skill metadata. Exit 2 with
             a unified diff if README is stale.
    --write  Update README.md in place between marker comments.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from difflib import unified_diff
from pathlib import Path

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / "skills"
README = REPO_ROOT / "README.md"

CATEGORIES: list[tuple[str, str, str | None]] = [
    (
        "direction",
        "Creative direction",
        "Set aesthetic posture, visual grammar, chromatic architecture, and anti-cliche boundaries before building.",
    ),
    (
        "design-and-copy",
        "Typography, layout, and copy",
        "Expressive type hierarchy, authored editorial voice, asymmetric spatial compositions, and GPU-friendly motion.",
    ),
    (
        "build",
        "Frontend implementation",
        "Translate creative direction, typography, layout, and motion specs into semantic, responsive production code.",
    ),
    (
        "qa",
        "Quality assurance",
        "Verify visual craft, typographic integrity, 60fps motion, responsiveness, and accessibility before shipping.",
    ),
]
CATEGORY_IDS = {cid for cid, _, _ in CATEGORIES}

MARKERS = [
    "COUNT_INTRO",
    "COUNT_WHATYOUGET",
    "COUNT_TOC",
    "COUNT_CATALOG_HEADER",
    "COUNT_CATALOG_INTRO",
    "CATALOG",
]


@dataclass(frozen=True)
class Skill:
    slug: str
    name: str
    description: str
    category: str
    catalog_summary: str
    display_order: int | None


def _parse_simple_yaml(frontmatter_text: str) -> dict:
    data: dict = {}
    for raw_line in frontmatter_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"Unsupported frontmatter line: {raw_line}")
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1].replace('\\"', '"')
        elif val.isdigit():
            val = int(val)  # type: ignore[assignment]
        data[key] = val
    return data


def parse_frontmatter(skill_md: Path) -> dict:
    """Read SKILL.md and return its YAML frontmatter as a dict."""
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError(f"{skill_md}: no YAML frontmatter delimited by --- markers")
    if yaml is not None:
        data = yaml.safe_load(match.group(1))
    else:
        data = _parse_simple_yaml(match.group(1))
    if not isinstance(data, dict):
        raise ValueError(f"{skill_md}: frontmatter is not a YAML dict")
    return data


def load_skills() -> list[Skill]:
    """Walk SKILLS_DIR and return validated Skill records."""
    skills: list[Skill] = []
    errors: list[str] = []
    for entry in sorted(SKILLS_DIR.iterdir()):
        if not entry.is_dir():
            continue
        skill_md = entry / "SKILL.md"
        if not skill_md.exists():
            continue
        try:
            fm = parse_frontmatter(skill_md)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        name = fm.get("name")
        description = fm.get("description")
        category = fm.get("category")
        catalog_summary = fm.get("catalog_summary")
        display_order = fm.get("display_order")
        missing = [
            label
            for label, value in (
                ("name", name),
                ("description", description),
                ("category", category),
                ("catalog_summary", catalog_summary),
            )
            if not value
        ]
        if missing:
            errors.append(
                f"{entry.name}: missing frontmatter fields: {', '.join(missing)}"
            )
            continue
        if category not in CATEGORY_IDS:
            allowed = ", ".join(sorted(CATEGORY_IDS))
            errors.append(
                f"{entry.name}: unknown category '{category}'. Allowed values: {allowed}"
            )
            continue
        desc_len = len(str(description))
        if desc_len > 1024:
            errors.append(
                f"{entry.name}: description is {desc_len} characters, "
                f"exceeds the 1024-character portability cap"
            )
            continue
        skills.append(
            Skill(
                slug=entry.name,
                name=str(name),
                description=str(description),
                category=str(category),
                catalog_summary=str(catalog_summary),
                display_order=int(display_order) if display_order is not None else None,
            )
        )
    if errors:
        raise SystemExit("Skill frontmatter validation failed:\n  " + "\n  ".join(errors))
    return skills


def group_by_category(skills: list[Skill]) -> dict[str, list[Skill]]:
    grouped: dict[str, list[Skill]] = {cid: [] for cid, _, _ in CATEGORIES}
    for skill in skills:
        grouped[skill.category].append(skill)
    sentinel = 10_000
    for items in grouped.values():
        items.sort(
            key=lambda s: (s.display_order if s.display_order is not None else sentinel, s.slug)
        )
    return grouped


def count_reference_files() -> int:
    total = 0
    for entry in sorted(SKILLS_DIR.iterdir()):
        if not entry.is_dir():
            continue
        ref_dir = entry / "references"
        if not ref_dir.exists():
            continue
        for ref in ref_dir.rglob("*"):
            if ref.is_file():
                total += 1
    return total


def generate_intro_blockquote(total: int) -> str:
    return (
        f"> {total} composable Claude Skills for building high-craft editorial, "
        "brand, and portfolio websites centered on typography, layout originality, "
        "and choreographed motion."
    )


def generate_whatyouget(total: int, ref_total: int, cat_total: int) -> str:
    return (
        f"- **{total} skills** across {cat_total} lifecycle stages, each with a complete `SKILL.md` and runnable references\n"
        f"- **{ref_total} reference files** (aesthetic registers, curated font pairings, layout topologies, motion curves, CSS/HTML/React patterns, and QA scripts)"
    )


def generate_toc_link(total: int) -> str:
    return f"- [The {total}-skill bundle](#the-{total}-skill-bundle)"


def generate_catalog_header(total: int) -> str:
    return f"## The {total}-skill bundle"


def generate_catalog_intro(total: int) -> str:
    return (
        f"All {total} skills work standalone or chain end-to-end from blank brief to verified launch."
    )


def generate_catalog(grouped: dict[str, list[Skill]]) -> str:
    lines: list[str] = []
    for index, (cid, title, intro) in enumerate(CATEGORIES):
        items = grouped.get(cid, [])
        lines.append(f"### {title} ({len(items)})")
        lines.append("")
        if intro:
            lines.append(intro)
            lines.append("")
        lines.append("| Skill | What it covers |")
        lines.append("|---|---|")
        for skill in items:
            lines.append(
                f"| [`{skill.slug}`](skills/{skill.slug}/SKILL.md) | {skill.catalog_summary} |"
            )
        if index < len(CATEGORIES) - 1:
            lines.append("")
    return "\n".join(lines)


def replace_block(text: str, marker: str, new_content: str) -> str:
    pattern = re.compile(
        rf"(<!-- {re.escape(marker)}:START -->)(.*?)(<!-- {re.escape(marker)}:END -->)",
        re.DOTALL,
    )
    matches = list(pattern.finditer(text))
    if not matches:
        raise ValueError(f"Marker pair '{marker}' not found in README.md")
    if len(matches) > 1:
        raise ValueError(f"Marker pair '{marker}' appears more than once in README.md")
    replacement = f"\\1\n{new_content}\n\\3"
    return pattern.sub(replacement, text, count=1)


def replace_badge_count(text: str, total: int) -> str:
    badge_pattern = re.compile(
        r"\[!\[Skills\]\(https://img\.shields\.io/badge/Skills-(\d+)-blue\.svg\)\]"
        r"\(#the-(\d+)-skill-bundle\)"
    )
    matches = list(badge_pattern.finditer(text))
    if not matches:
        raise ValueError("Skills badge markdown pattern not found in README.md")
    if len(matches) > 1:
        raise ValueError("Skills badge markdown pattern appears more than once in README.md")
    replacement = (
        f"[![Skills](https://img.shields.io/badge/Skills-{total}-blue.svg)]"
        f"(#the-{total}-skill-bundle)"
    )
    return badge_pattern.sub(replacement, text, count=1)


def render_readme(text: str, skills: list[Skill]) -> str:
    grouped = group_by_category(skills)
    total = len(skills)
    ref_total = count_reference_files()
    cat_total = len(CATEGORIES)
    text = replace_badge_count(text, total)
    text = replace_block(text, "COUNT_INTRO", generate_intro_blockquote(total))
    text = replace_block(
        text, "COUNT_WHATYOUGET", generate_whatyouget(total, ref_total, cat_total)
    )
    text = replace_block(text, "COUNT_TOC", generate_toc_link(total))
    text = replace_block(text, "COUNT_CATALOG_HEADER", generate_catalog_header(total))
    text = replace_block(text, "COUNT_CATALOG_INTRO", generate_catalog_intro(total))
    text = replace_block(text, "CATALOG", generate_catalog(grouped))
    return text


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate README catalog content from skill folder metadata."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Exit non-zero if README is stale.")
    mode.add_argument("--write", action="store_true", help="Update README.md in place.")
    args = parser.parse_args()

    if not SKILLS_DIR.exists():
        print(f"ERROR: skills/ directory not found at {SKILLS_DIR}", file=sys.stderr)
        return 1

    try:
        skills = load_skills()
    except SystemExit as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    current = README.read_text(encoding="utf-8")
    try:
        updated = render_readme(current, skills)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.check:
        if current == updated:
            return 0
        diff = unified_diff(
            current.splitlines(keepends=True),
            updated.splitlines(keepends=True),
            fromfile="README.md (current)",
            tofile="README.md (generated)",
        )
        sys.stdout.writelines(diff)
        print("\nREADME catalog is stale. Run: python3 scripts/generate_readme_catalog.py --write")
        return 2

    README.write_text(updated, encoding="utf-8", newline="\n")
    ref_total = count_reference_files()
    print(f"Updated {len(MARKERS)} sections in README.md ({len(skills)} skills, {ref_total} references)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
