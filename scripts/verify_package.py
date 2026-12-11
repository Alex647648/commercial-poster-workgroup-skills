#!/usr/bin/env python3
"""Check the distributable skill inventory and case assets without dependencies."""

import json
from pathlib import Path


root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
skills = manifest["skills"]
assert len(skills) == manifest["skill_count"] == 7
assert len({item["name"] for item in skills}) == len(skills)

for item in skills:
    skill_dir = root / item["path"]
    entry = skill_dir / "SKILL.md"
    assert entry.is_file(), f"Missing skill: {entry}"
    text = entry.read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"Missing frontmatter: {entry}"
    assert f"name: {item['name']}\n" in text.split("---", 2)[1], entry

case_dir = root / "skills/commercial-poster-workgroup/assets/jungle-case"
assert len(list((case_dir / "posters").glob("*.png"))) == manifest["case"]["poster_count"]
assert len(list((case_dir / "product-references").glob("*.jpg"))) == manifest["case"]["product_reference_count"]
assert (root / manifest["case"]["entry"]).is_file()
visual_dir = root / "skills/commercial-poster-workgroup/assets/training-collar-v5/posters"
assert len(list(visual_dir.glob("*.jpg"))) == manifest["visual_reference"]["poster_preview_count"]
assert (root / manifest["visual_reference"]["entry"]).is_file()
print("Package valid: 7 skills, 4 Jungle posters, 4 product references, 4 V5 visual previews")
