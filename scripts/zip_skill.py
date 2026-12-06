#!/usr/bin/env python3
"""Zip one skill folder for the claude.ai upload or the developer API.

    python scripts/zip_skill.py edit-crisp            # -> dist/edit-crisp.zip
    python scripts/zip_skill.py edit-crisp -o ~/Desktop

The zip holds <name>/SKILL.md and everything it references (references/,
scripts/, assets/ ...). The testing files stay out: fixtures/ and RUNS.md,
plus dotfiles and __pycache__. The frontmatter is checked first, so a zip
claude.ai would reject is never written.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
EXCLUDE_DIRS = {"fixtures", "__pycache__"}
EXCLUDE_FILES = {"RUNS.md"}


def check_frontmatter(skill_md: Path, folder: str) -> list[str]:
    text = skill_md.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ["SKILL.md has no frontmatter"]
    fm = m.group(1)
    errors = []
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name:
        errors.append("frontmatter has no name")
    elif name.group(1).strip() != folder:
        errors.append(f"name '{name.group(1).strip()}' does not match folder '{folder}'")
    elif not re.fullmatch(r"[a-z0-9-]{1,64}", folder):
        errors.append("name must be lowercase letters, digits and hyphens, at most 64 chars")
    if not desc:
        errors.append("frontmatter has no description")
    elif len(desc.group(1)) > 1024:
        errors.append(f"description is {len(desc.group(1))} chars; the limit is 1024")
    return errors


def included(path: Path, root: Path) -> bool:
    rel = path.relative_to(root)
    if any(p.startswith(".") for p in rel.parts):
        return False
    if any(p in EXCLUDE_DIRS for p in rel.parts[:-1]) or rel.parts[0] in EXCLUDE_DIRS:
        return False
    return rel.name not in EXCLUDE_FILES


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skill", help="skill folder name (or path)")
    ap.add_argument("-o", "--out", type=Path, default=REPO / "dist", help="output folder (default: dist/)")
    args = ap.parse_args()

    root = Path(args.skill)
    if not root.is_dir():
        root = REPO / args.skill
    root = root.resolve()
    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        print(f"Error: no SKILL.md in {root}", file=sys.stderr)
        return 1
    errors = check_frontmatter(skill_md, root.name)
    if errors:
        for e in errors:
            print(f"Error: {e}", file=sys.stderr)
        return 1

    args.out.mkdir(parents=True, exist_ok=True)
    out = args.out / f"{root.name}.zip"
    files = sorted(p for p in root.rglob("*") if p.is_file() and included(p, root))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, Path(root.name) / p.relative_to(root))
    print(out)
    for p in files:
        print(f"  {root.name}/{p.relative_to(root)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
