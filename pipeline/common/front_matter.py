"""Front matter checks for posts and drafts (spec §5.3).

Run from `pipeline/`:  uv run python -m common.front_matter ../_posts ../_drafts
Exits 1 and prints one line per problem; prints nothing when every file passes.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

DESCRIPTION_MAX = 160
# Posts dated before the §5.3 spec keep their old description and tags; only `date` is checked.
LEGACY_BEFORE = "2026-10"
REPO_ROOT = Path(__file__).resolve().parents[2]
TAGS_FILE = REPO_ROOT / "_data" / "tags.yml"


def allowed_tags(path: Path = TAGS_FILE) -> set[str]:
    return set(yaml.safe_load(path.read_text(encoding="utf-8")) or [])


def front_matter(text: str) -> dict | None:
    """The YAML block between the leading `---` lines, or None when there is none."""
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    data = yaml.safe_load(parts[1])
    return data if isinstance(data, dict) else {}


def problems(text: str, tags: set[str], legacy: bool = False) -> list[str]:
    fm = front_matter(text)
    if fm is None:
        return []
    found = []
    if "date" in fm and fm["date"] in (None, ""):
        found.append("empty `date:` fails the whole Jekyll build; remove the key or set a date")
    if legacy:
        return found
    description = fm.get("description")
    if isinstance(description, str) and len(description) > DESCRIPTION_MAX:
        found.append(f"description is {len(description)} chars (max {DESCRIPTION_MAX})")
    for tag in fm.get("tags") or []:
        if tag not in tags:
            found.append(f"tag {tag!r} is not in _data/tags.yml")
    return found


def check_paths(paths: list[Path], tags: set[str]) -> list[str]:
    files = []
    for p in paths:
        files.extend(sorted(p.glob("*.md")) if p.is_dir() else [p])
    report = []
    for f in files:
        if f.name == "template.md" or not f.is_file():
            continue
        legacy = f.name[:7] < LEGACY_BEFORE and f.name[:4].isdigit()
        for msg in problems(f.read_text(encoding="utf-8"), tags, legacy):
            report.append(f"{f}: {msg}")
    return report


def main(argv: list[str]) -> int:
    report = check_paths([Path(a) for a in argv], allowed_tags())
    for line in report:
        print(line)
    return 1 if report else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
