#!/usr/bin/env python3
"""Package each skill folder into a deterministic .zip archive for Claude.ai upload.

Writes one zip per skill into dist/claude-ai/<skill-name>.zip containing
<skill-name>/SKILL.md and <skill-name>/references/...
"""

from __future__ import annotations

import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / "skills"
OUT_DIR = REPO_ROOT / "dist" / "claude-ai"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def build_zip(skill_dir: Path, dest_zip: Path) -> int:
    files = sorted(p for p in skill_dir.rglob("*") if p.is_file())
    with zipfile.ZipFile(dest_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in files:
            arcname = f"{skill_dir.name}/{file_path.relative_to(skill_dir).as_posix()}"
            info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
            info.external_attr = 0o644 << 16
            zf.writestr(info, file_path.read_bytes())
    return len(files)


def main() -> int:
    if not SKILLS_DIR.exists():
        raise SystemExit(f"skills/ directory not found at {SKILLS_DIR}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    for skill_dir in skill_dirs:
        dest = OUT_DIR / f"{skill_dir.name}.zip"
        count = build_zip(skill_dir, dest)
        print(f"Packaged {dest.relative_to(REPO_ROOT)} ({count} files)")

    print(f"Done. Packaged {len(skill_dirs)} skills into {OUT_DIR.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
