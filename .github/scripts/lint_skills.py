#!/usr/bin/env python3
"""
Lint script for the Editorial Website Skills bundle.

Validates structural and authoring conventions documented in SKILL_AUTHORING.md.
Run from repo root via `python3 .github/scripts/lint_skills.py`.
"""

from __future__ import annotations

import ast
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None


REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = REPO_ROOT / "skills"
README = REPO_ROOT / "README.md"

SKILL_MD_LINE_LIMIT = 500
SKILL_MD_LINE_TARGET = 400
REFERENCE_LINE_LIMIT = 500

CANONICAL_SECTIONS = [
    "When to use",
    "When NOT to use",
    "Required inputs",
    "The framework",
    "Workflow",
    "Failure patterns",
    "Output format",
    "Reference files",
]

ALLOWED_CATEGORIES = {"direction", "design-and-copy", "build", "qa"}


@dataclass
class LintResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def fail(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def merge(self, other: "LintResult") -> None:
        self.errors.extend(other.errors)
        self.warnings.extend(other.warnings)

    @property
    def ok(self) -> bool:
        return not self.errors


def list_skill_dirs() -> list[Path]:
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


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


def parse_frontmatter(skill_md: Path) -> tuple[dict, str]:
    text = read_text(skill_md)
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("No YAML frontmatter delimited by --- markers")
    frontmatter_text, body = match.group(1), match.group(2)
    if yaml is not None:
        try:
            data = yaml.safe_load(frontmatter_text)
        except yaml.YAMLError as exc:
            raise ValueError(f"YAML parse error: {exc}")
    else:
        data = _parse_simple_yaml(frontmatter_text)
    if not isinstance(data, dict):
        raise ValueError("Frontmatter is not a dict")
    return data, body


def check_em_dashes(result: LintResult) -> None:
    """Em dashes are forbidden anywhere in tracked Markdown."""
    for md in REPO_ROOT.rglob("*.md"):
        if any(part in (".git", "node_modules", "dist") for part in md.parts):
            continue
        text = read_text(md)
        if "\u2014" in text:
            for i, line in enumerate(text.splitlines(), start=1):
                if "\u2014" in line:
                    result.fail(f"Em dash found in {md.relative_to(REPO_ROOT)}:{i}")


def check_frontmatter_and_name_match(result: LintResult) -> None:
    """Every SKILL.md must have valid frontmatter matching authoring spec."""
    for skill_dir in list_skill_dirs():
        skill_md = skill_dir / "SKILL.md"
        rel = skill_md.relative_to(REPO_ROOT)
        if not skill_md.exists():
            result.fail(f"Missing SKILL.md in {skill_dir.relative_to(REPO_ROOT)}")
            continue
        try:
            fm, _ = parse_frontmatter(skill_md)
        except ValueError as exc:
            result.fail(f"{rel}: {exc}")
            continue
        name = fm.get("name")
        description = fm.get("description")
        category = fm.get("category")
        catalog_summary = fm.get("catalog_summary")

        if not name:
            result.fail(f"{rel}: missing 'name' in frontmatter")
        elif name != skill_dir.name:
            result.fail(f"{rel}: frontmatter name '{name}' does not match folder '{skill_dir.name}'")

        if not description:
            result.fail(f"{rel}: missing 'description' in frontmatter")
        else:
            desc_len = len(str(description).strip())
            if desc_len < 80:
                result.warn(f"{rel}: description is short ({desc_len} chars); aim for 2-4 sentences")
            if desc_len > 1024:
                result.fail(f"{rel}: description is {desc_len} chars (hard cap 1024)")

        if not category:
            result.fail(f"{rel}: missing 'category' in frontmatter")
        elif category not in ALLOWED_CATEGORIES:
            result.fail(f"{rel}: unknown category '{category}'")

        if not catalog_summary:
            result.fail(f"{rel}: missing 'catalog_summary' in frontmatter")
        elif len(str(catalog_summary).strip()) > 140:
            result.warn(f"{rel}: catalog_summary exceeds 140 chars")


def check_canonical_sections(result: LintResult) -> None:
    """Every SKILL.md must contain all 8 canonical H2 sections in exact order."""
    for skill_dir in list_skill_dirs():
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            continue
        rel = skill_md.relative_to(REPO_ROOT)
        lines = read_text(skill_md).splitlines()
        in_fence = False
        h2s: list[str] = []
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence and stripped.startswith("## "):
                h2s.append(stripped[3:].strip())

        positions: list[tuple[str, int]] = []
        for section in CANONICAL_SECTIONS:
            idx = None
            for i, h2 in enumerate(h2s):
                if h2 == section or h2.startswith(f"{section}:"):
                    idx = i
                    break
            if idx is None:
                result.fail(f"{rel}: missing canonical section '## {section}'")
            else:
                positions.append((section, idx))

        # Verify order and disallow unapproved non-canonical H2 sections
        indices = [idx for _, idx in positions]
        if indices != sorted(indices):
            result.fail(f"{rel}: canonical sections are out of order")

        matched_indices = set(indices)
        for i, h2 in enumerate(h2s):
            if i not in matched_indices and not h2.startswith("Deep dive:"):
                result.fail(f"{rel}: non-canonical H2 section '## {h2}'")


def extract_reference_section(text: str) -> str | None:
    lines = text.splitlines()
    in_code_fence = False
    section_starts: list[int] = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_fence = not in_code_fence
            continue
        if not in_code_fence and stripped == "## Reference files":
            section_starts.append(i)
    if not section_starts:
        return None
    start = section_starts[-1]
    in_code_fence = False
    section_lines: list[str] = []
    for i in range(start + 1, len(lines)):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_fence = not in_code_fence
            section_lines.append(line)
            continue
        if not in_code_fence and stripped.startswith("## "):
            break
        section_lines.append(line)
    return "\n".join(section_lines)


def check_reference_files_match(result: LintResult) -> None:
    """SKILL.md 'Reference files' list must match actual files in references/."""
    ref_pattern = re.compile(r"`references/([^`]+)`")
    for skill_dir in list_skill_dirs():
        skill_md = skill_dir / "SKILL.md"
        ref_dir = skill_dir / "references"
        if not skill_md.exists():
            continue
        text = read_text(skill_md)
        section_text = extract_reference_section(text)
        if section_text is None:
            result.fail(f"{skill_md.relative_to(REPO_ROOT)}: missing '## Reference files' section")
            continue
        cited_refs = set(ref_pattern.findall(section_text))
        actual_refs = set()
        if ref_dir.exists():
            actual_refs = {p.name for p in ref_dir.iterdir() if p.is_file()}
        if not actual_refs:
            result.fail(f"{skill_dir.relative_to(REPO_ROOT)}: references/ must contain at least one file")
        for name in sorted(cited_refs - actual_refs):
            result.fail(f"{skill_md.relative_to(REPO_ROOT)}: cites references/{name} but file does not exist")
        for name in sorted(actual_refs - cited_refs):
            result.fail(f"{skill_dir.relative_to(REPO_ROOT)}/references/{name}: orphan file not cited from SKILL.md")


def check_cross_skill_references(result: LintResult) -> None:
    """Cross-skill references matching skill prefixes must name existing skills."""
    skill_names = {p.name for p in list_skill_dirs()}
    pattern = re.compile(r"`([a-z][a-z0-9]*(?:-[a-z0-9]+)+)`")
    known_prefixes = ("editorial-", "website-", "brand-", "design-", "frontend-", "qa-")
    for skill_dir in list_skill_dirs():
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            continue
        text = read_text(skill_md)
        for match in pattern.finditer(text):
            candidate = match.group(1)
            if candidate in skill_names:
                continue
            if any(candidate.startswith(p) for p in known_prefixes):
                # Allow non-skill CSS/file identifiers like editorial-hero or design-tokens.md
                if candidate.endswith((".md", ".css", ".js", ".html", ".json")):
                    continue
                # Check if line context mentions skill/use/see
                line_start = text.rfind("\n", 0, match.start()) + 1
                line_end = text.find("\n", match.end())
                line = text[line_start : len(text) if line_end == -1 else line_end]
                if any(tok in line.lower() for tok in ("use `", "see `", "skill", "downstream", "upstream")):
                    result.fail(
                        f"{skill_md.relative_to(REPO_ROOT)}: references unknown skill `{candidate}`"
                    )


def check_line_lengths(result: LintResult) -> None:
    for skill_dir in list_skill_dirs():
        skill_md = skill_dir / "SKILL.md"
        if skill_md.exists():
            n = len(read_text(skill_md).splitlines())
            rel = skill_md.relative_to(REPO_ROOT)
            if n > SKILL_MD_LINE_LIMIT:
                result.fail(f"{rel}: {n} lines (hard cap is {SKILL_MD_LINE_LIMIT})")
            elif n > SKILL_MD_LINE_TARGET:
                result.warn(f"{rel}: {n} lines (target is under {SKILL_MD_LINE_TARGET})")
        ref_dir = skill_dir / "references"
        if ref_dir.exists():
            for ref in ref_dir.iterdir():
                if not ref.is_file() or ref.suffix != ".md":
                    continue
                n = len(read_text(ref).splitlines())
                rel = ref.relative_to(REPO_ROOT)
                if n > REFERENCE_LINE_LIMIT:
                    result.warn(f"{rel}: {n} lines (target is under {REFERENCE_LINE_LIMIT})")


def check_readme_catalog_count(result: LintResult) -> None:
    if not README.exists():
        result.fail("README.md not found")
        return
    text = read_text(README)
    actual = len(list_skill_dirs())
    for match in re.finditer(r"badge/Skills-(\d+)-", text):
        if int(match.group(1)) != actual:
            result.fail(f"README.md badge claims {match.group(1)} skills, actual is {actual}")
    for match in re.finditer(r"## The (\d+)-skill bundle", text):
        if int(match.group(1)) != actual:
            result.fail(f"README.md catalog header claims {match.group(1)} skills, actual is {actual}")


SKILL_COUNT = re.compile(
    r"(?<![\w.])~?\d+(?:\s*\+\s*\d+)?(?:-|\s+)(?:[A-Za-z][\w'-]*\s+){0,4}skills?\b",
    re.IGNORECASE,
)
SKILLS_BADGE = re.compile(r"\[!\[Skills\]\(https://img\.shields\.io/badge/Skills-\d+-blue\.svg\)\]\([^)]*\)")
GENERATED_BLOCK = re.compile(r"<!-- ([A-Z0-9_]+):START -->.*?<!-- \1:END -->", re.DOTALL)
COUNT_SCAN_SKIP_DIRS = {".git", "node_modules", "dist", "skills"}


def blank_generated_blocks(text: str) -> str:
    text = SKILLS_BADGE.sub("", text)
    return GENERATED_BLOCK.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def python_docstrings(path: Path) -> Iterable[tuple[int, str]]:
    try:
        tree = ast.parse(read_text(path))
    except SyntaxError:
        return
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        doc = ast.get_docstring(node, clean=False)
        if doc is not None:
            yield node.body[0].lineno, doc


def check_bare_skill_counts(result: LintResult) -> None:
    found: list[str] = []
    if README.exists():
        lines = blank_generated_blocks(read_text(README)).splitlines()
        for number, line in enumerate(lines, 1):
            for match in SKILL_COUNT.finditer(line):
                found.append(f"README.md:{number}: {match.group(0)!r}")
    for path in sorted(REPO_ROOT.rglob("*.py")):
        rel = path.relative_to(REPO_ROOT)
        if COUNT_SCAN_SKIP_DIRS & set(rel.parts):
            continue
        for start, doc in python_docstrings(path):
            for offset, line in enumerate(doc.splitlines()):
                for match in SKILL_COUNT.finditer(line):
                    found.append(f"{rel.as_posix()}:{start + offset}: {match.group(0)!r}")
    for item in found:
        result.fail(f"Bare skill count at {item}. Move inside generator markers.")


def check_readme_catalog_generated(result: LintResult) -> None:
    generator = REPO_ROOT / "scripts" / "generate_readme_catalog.py"
    if not generator.exists():
        result.fail("scripts/generate_readme_catalog.py not found")
        return
    proc = subprocess.run(
        [sys.executable, str(generator), "--check"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        detail = (proc.stdout or proc.stderr or "").strip()
        result.fail("README catalog out of sync. Run: python3 scripts/generate_readme_catalog.py --write\n" + detail)


CHECKS: list[Callable[[LintResult], None]] = [
    check_em_dashes,
    check_frontmatter_and_name_match,
    check_canonical_sections,
    check_reference_files_match,
    check_cross_skill_references,
    check_line_lengths,
    check_readme_catalog_count,
    check_bare_skill_counts,
    check_readme_catalog_generated,
]


def main() -> int:
    print(f"Linting catalog at {REPO_ROOT}")
    if not SKILLS_DIR.exists():
        print(f"ERROR: skills/ directory not found at {SKILLS_DIR}", file=sys.stderr)
        return 1
    skill_count = len(list_skill_dirs())
    print(f"Found {skill_count} skill folders.\n")
    result = LintResult()
    for check in CHECKS:
        sub = LintResult()
        try:
            check(sub)
        except Exception as exc:
            sub.fail(f"Internal error in {check.__name__}: {exc}")
        status = "OK" if sub.ok else "FAIL"
        warn_suffix = f" ({len(sub.warnings)} warnings)" if sub.warnings else ""
        print(f"  [{status}] {check.__name__}{warn_suffix}")
        for err in sub.errors:
            print(f"        ERROR: {err}")
        for warn in sub.warnings:
            print(f"        WARN:  {warn}")
        result.merge(sub)
    print()
    if result.ok:
        print(f"PASSED: {skill_count} skills validated, {len(result.warnings)} warnings.")
        return 0
    print(f"FAILED: {len(result.errors)} errors, {len(result.warnings)} warnings.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
