#!/usr/bin/env python3
"""Check Humanizer's package files without external dependencies."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def read_package_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        raise SystemExit(f"Cannot read {path.relative_to(ROOT)}: {error}")


def read_plugin(directory: str) -> dict:
    path = ROOT / directory / "plugin.json"
    try:
        return json.loads(read_package_file(path))
    except json.JSONDecodeError as error:
        raise SystemExit(f"Fix the JSON in {path.relative_to(ROOT)}: {error}")


SKILL_PATH = ROOT / "SKILL.md"
SKILL = read_package_file(SKILL_PATH)
README = read_package_file(ROOT / "README.md")
CHANGELOG = read_package_file(ROOT / "CHANGELOG.md")
PLUGIN = read_plugin(".claude-plugin")
CURSOR_PLUGIN = read_plugin(".cursor-plugin")
CODEX_PLUGIN = read_plugin(".codex-plugin")


def require_match(match: re.Match[str] | None, message: str) -> re.Match[str]:
    if match is None:
        raise SystemExit(message)
    return match


def numbered_patterns(matches: list[tuple[str, str]], where: str) -> dict[int, str]:
    # A dict keeps only the last entry for a number, so check for repeats first.
    numbers = [int(number) for number, _ in matches]
    repeated = sorted({number for number in numbers if numbers.count(number) > 1})
    if repeated:
        raise SystemExit(f"Use each pattern number once in {where}: {repeated}")
    return {int(number): name for number, name in matches}


yaml_metadata = require_match(
    re.match(r"\A---\n(.*?)\n---\n", SKILL, re.DOTALL),
    "SKILL.md must begin with YAML metadata",
).group(1)

for unsupported_field in ("version:", "compatibility:", "allowed-tools:"):
    if re.search(rf"(?m)^{re.escape(unsupported_field)}", yaml_metadata):
        raise SystemExit(f"Remove unsupported YAML field: {unsupported_field[:-1]}")

# A fork release adds a suffix such as -fn.1 to the upstream version it builds on.
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.]+)?"
skill_version = require_match(
    re.search(rf'(?m)^\s+version:\s*["\']?({VERSION})["\']?\s*$', yaml_metadata),
    "Add metadata.version to SKILL.md as a three-part version",
).group(1)
changelog_version = require_match(
    re.search(rf"(?m)^## ({VERSION})$", CHANGELOG),
    "Add a version heading to CHANGELOG.md",
).group(1)

package_versions = {
    skill_version,
    changelog_version,
    str(PLUGIN.get("version", "")),
    str(CURSOR_PLUGIN.get("version", "")),
    str(CODEX_PLUGIN.get("version", "")),
}
if len(package_versions) != 1:
    raise SystemExit(
        f"Use one package version in all files: {sorted(package_versions)}"
    )

# GitHub CLI reads blobs directly, so a symlink would install its target path as text.
# Download ZIP omits the CLI copy through .gitattributes.
cli_skill = ROOT / "skills" / "humanizer" / "SKILL.md"
expected = {SKILL_PATH}
if (ROOT / ".git").exists() or (ROOT / "skills").exists():
    expected.add(cli_skill)
    if (
        not cli_skill.is_file()
        or cli_skill.is_symlink()
        or cli_skill.read_bytes() != SKILL_PATH.read_bytes()
    ):
        raise SystemExit("Refresh the GitHub CLI copy: cp SKILL.md skills/humanizer/SKILL.md")
if SKILL_PATH.is_symlink() or set(ROOT.rglob("SKILL.md")) != expected:
    raise SystemExit("Keep only the root SKILL.md and its GitHub CLI copy")

# SKILL.md loads files from references/, so every install must ship them. The
# GitHub CLI installs only skills/humanizer/, which needs its own copy.
for reference in sorted(set(re.findall(r"`(references/[^`<>]+)`", SKILL))):
    if not (ROOT / reference).is_file():
        raise SystemExit(f"SKILL.md loads {reference}, which does not exist")


def reference_files(directory: Path) -> dict[Path, Path]:
    if not directory.is_dir():
        return {}
    return {path.relative_to(directory): path for path in directory.rglob("*") if path.is_file()}


if cli_skill in expected:
    root_references = reference_files(ROOT / "references")
    cli_references = reference_files(cli_skill.parent / "references")
    if (cli_skill.parent / "references").is_symlink():
        raise SystemExit("Replace the skills/humanizer/references symlink with a real copy")
    if set(root_references) != set(cli_references) or any(
        cli_references[name].is_symlink()
        or cli_references[name].read_bytes() != root_references[name].read_bytes()
        for name in root_references
    ):
        raise SystemExit(
            "Refresh the GitHub CLI references: "
            "rm -rf skills/humanizer/references && cp -R references skills/humanizer/"
        )

if PLUGIN.get("skills") != ["./"]:
    raise SystemExit("Point the Claude plugin skill loader at the repo root")
if CURSOR_PLUGIN.get("name") != "humanizer":
    raise SystemExit("Set the Cursor plugin name to humanizer")
if "skills" in CURSOR_PLUGIN:
    raise SystemExit("Omit skills from the Cursor plugin so it loads the root SKILL.md")

skill_description = " ".join(
    require_match(
        re.search(r"(?m)^description: \|\n((?:  .*\n)+)", yaml_metadata + "\n"),
        "Write the SKILL.md description as an indented block",
    ).group(1).split()
)
MARKETPLACE = json.loads(read_package_file(ROOT / ".claude-plugin" / "marketplace.json"))
package_descriptions = {
    str(PLUGIN.get("description", "")),
    str(CURSOR_PLUGIN.get("description", "")),
    str(CODEX_PLUGIN.get("description", "")),
    *(str(plugin.get("description", "")) for plugin in MARKETPLACE.get("plugins", [])),
}
if len(package_descriptions) != 1 or not skill_description.startswith(
    next(iter(package_descriptions))
):
    raise SystemExit(
        "Use the first sentence of the SKILL.md description in every plugin manifest: "
        f"{sorted(package_descriptions)}"
    )


skill_patterns = numbered_patterns(
    re.findall(r"(?m)^### ([0-9]+)\. (.+)$", SKILL), "SKILL.md"
)
pattern_numbers = list(skill_patterns)
pattern_count = len(pattern_numbers)
if pattern_count == 0 or pattern_numbers != list(range(1, pattern_count + 1)):
    raise SystemExit(f"Number SKILL.md patterns from 1 upward without gaps: {pattern_numbers}")

readme_patterns = numbered_patterns(
    re.findall(r"(?m)^\| ([0-9]+) \| \*\*(.+?)\*\*", README), "the README tables"
)
if sorted(readme_patterns) != pattern_numbers:
    raise SystemExit(
        f"List patterns 1 through {pattern_count} once each in the README tables: {sorted(readme_patterns)}"
    )
renamed = [
    f"{number}: {readme_patterns[number]!r} should be {name!r}"
    for number, name in skill_patterns.items()
    if readme_patterns[number] != name
]
if renamed:
    raise SystemExit("Match the README pattern names to SKILL.md: " + "; ".join(renamed))
if f"## The {pattern_count} patterns" not in README:
    raise SystemExit(f"Title the README pattern section 'The {pattern_count} patterns'")

# A renumber can leave a section reference pointing at the wrong pattern or at
# nothing. CHANGELOG.md keeps the numbers each release used, so read SKILL.md only.
skill_references = sorted({int(number) for number in re.findall(r"§([0-9]+)", SKILL)})
missing_patterns = [
    number for number in skill_references if not 1 <= number <= pattern_count
]
if missing_patterns:
    raise SystemExit(
        f"Point every SKILL.md section reference at a pattern from 1 to "
        f"{pattern_count}: {missing_patterns}"
    )

# The references cite the same patterns, so they get the same range check, and
# each labelled `**§N Name**` must carry the heading SKILL.md gives that number.
for reference_path in sorted((ROOT / "references").glob("*.md")):
    reference_text = read_package_file(reference_path)
    where = reference_path.relative_to(ROOT)
    bad_numbers = sorted(
        {
            int(number)
            for number in re.findall(r"§([0-9]+)", reference_text)
            if not 1 <= int(number) <= pattern_count
        }
    )
    if bad_numbers:
        raise SystemExit(
            f"Point every {where} section reference at a pattern from 1 to "
            f"{pattern_count}: {bad_numbers}"
        )
    mislabelled = [
        f"§{number} {name!r} should be {skill_patterns[int(number)]!r}"
        for number, name in re.findall(r"\*\*§([0-9]+) (.+?)\*\*", reference_text)
        if skill_patterns.get(int(number)) != name
    ]
    if mislabelled:
        raise SystemExit(f"Match the pattern names in {where} to SKILL.md: " + "; ".join(mislabelled))

# Every word of SKILL.md is read on each use, so the budget is in words.
skill_words = len(SKILL.split())
if skill_words > 5500:
    raise SystemExit(f"Keep SKILL.md at 5,500 words or fewer; it has {skill_words}")

print(f"Humanizer package v{skill_version} is valid")
