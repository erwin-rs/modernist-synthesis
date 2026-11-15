#!/usr/bin/env python3
"""Validate public skill metadata, local documentation links, and asset integrity."""
import json
from pathlib import Path
import re
import struct
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "modernist-synthesis"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def heading_ids(text):
    ids = set()
    for heading in re.findall(r"^#{1,6}\s+(.+)$", text, re.MULTILINE):
        ids.add(re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-"))
    return ids


def main():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    require(text.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
    metadata = yaml.safe_load(text.split("---", 2)[1])
    require(metadata.get("name") == SKILL.name, "Skill name must match its folder")
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", metadata["name"]),
            "Invalid skill name")
    require(len(metadata["name"]) <= 64, "Skill name is too long")
    description = metadata.get("description")
    require(isinstance(description, str) and 0 < len(description) <= 1024,
            "Description must contain 1–1024 characters")
    require(metadata.get("license") == "MIT", "Expected MIT license metadata")
    require(metadata.get("metadata", {}).get("author") == "fedeclavero",
            "Maintainer metadata is missing")
    require((SKILL / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(),
            "The installable skill must carry the repository license")
    config = json.loads((ROOT / "skills.sh.json").read_text())
    require(any(SKILL.name in g.get("skills", []) for g in config["groupings"]),
            "skills.sh.json must include the published skill")
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text())
    require(citation["version"] == metadata["metadata"]["version"],
            "Citation and skill versions differ")
    require(citation["license"] == metadata["license"], "Citation license differs")

    checked_links = 0
    for file in ROOT.rglob("*"):
        if not file.is_file() or ".git" in file.parts or "__pycache__" in file.parts:
            continue
        if file.suffix in {".md", ".txt", ".json", ".yml", ".cff", ".py"}:
            content = file.read_text(encoding="utf-8")
            require(not re.search(r"/(?:home|Users)/[^/\s]+/", content),
                    f"Private local path in {file.relative_to(ROOT)}")
        if file.suffix != ".md":
            continue
        for target in re.findall(r"\]\(([^)]+)\)", content):
            if re.match(r"(?:https?://|mailto:)", target):
                continue
            path, _, anchor = target.partition("#")
            dest = (file.parent / path).resolve() if path else file
            require(dest.is_relative_to(ROOT), f"Link escapes repository: {target}")
            require(dest.exists(), f"Broken link in {file.relative_to(ROOT)}: {target}")
            if anchor and dest.suffix == ".md":
                require(anchor in heading_ids(dest.read_text()),
                        f"Missing heading in {file.relative_to(ROOT)}: {target}")
            checked_links += 1

    manifest = json.loads((ROOT / "docs/images/manifest.json").read_text())
    require(len(manifest) == 5, "Expected four initial examples and one revision")
    for asset in manifest:
        file = ROOT / asset["preview"]
        data = file.read_bytes()
        require(data[:4] == b"RIFF" and data[8:12] == b"WEBP", f"Invalid WebP: {file}")
        require(struct.unpack("<I", data[4:8])[0] + 8 == len(data),
                f"Truncated WebP: {file}")
        require(len(data) == asset["preview_bytes"], f"Asset size differs: {file}")
    require(len(list(ROOT.glob("skills/*/SKILL.md"))) == 1,
            "Expected a single discoverable skill")
    print(f"Valid skill, license, directory config, {checked_links} local links, and 5 previews.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, yaml.YAMLError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
