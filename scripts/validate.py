#!/usr/bin/env python3
"""Validate the skill pack: frontmatter, file references, sources and catalog IDs.

Standard library only. Exits 1 and lists every problem found.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "principal-software-architect"
PREFIXES = (
    "X-MS|XDOM|XAPI|XENG|XDOC|DATA|DOM|API|REL|SEC|EVO|DOC|ENG|ALG"
    "|MS|CC|XC|XA|XD|XQ|XR|XS|XE|QA|P|X|G"
)
# "X-MS-…" in an output template is a placeholder, not an ID.
ID = re.compile(rf"\b(?:{PREFIXES})-[A-Z0-9]+(?:-[A-Z0-9]+)*\b(?!-…)(-\*)?")
# An ID is defined where it opens a heading, a table row or a list item.
DEFINITION = re.compile(rf"^\s*(?:#+\s|\|\s*|[-*]\s+)[*`]*((?:{PREFIXES})-[A-Z0-9-]*[A-Z0-9])\b(?!-\*)")
DOC_PATH = re.compile(r"\b(references|templates)/([A-Za-z0-9_-]+\.md)\b")


def check_frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return ["SKILL.md: missing frontmatter"]
    fields = {}
    key = None
    for line in match.group(1).splitlines():
        if top := re.match(r"([A-Za-z_-]+):\s*(.*)", line):
            key = top.group(1)
            fields[key] = top.group(2).lstrip(">|-").strip()
        elif key:
            fields[key] = f"{fields[key]} {line.strip()}".strip()
    problems = []
    if fields.get("name") != SKILL.name:
        problems.append(f"SKILL.md: name must be {SKILL.name!r}, got {fields.get('name')!r}")
    # 1024 characters is the Agent Skills limit: https://agentskills.io/specification
    size = len(fields.get("description", ""))
    if not 1 <= size <= 1024:
        problems.append(f"SKILL.md: description has {size} characters, expected 1-1024")
    return problems


def check_files(docs):
    problems = []
    for path, text in docs.items():
        for folder, name in sorted(set(DOC_PATH.findall(text))):
            if not (SKILL / folder / name).is_file():
                problems.append(f"{path.name}: {folder}/{name} does not exist")
    for path in docs:
        if path.parent != SKILL and path.name not in docs[SKILL / "SKILL.md"]:
            problems.append(f"{path.name}: never mentioned in SKILL.md, so agents cannot find it")
    return problems


def check_sources(docs):
    """Cite published works: a local PDF is not shipped, so nobody can follow it."""
    return [
        f"{path.name}:{number}: cites a local PDF, cite the published work instead"
        for path, text in docs.items()
        for number, line in enumerate(text.splitlines(), 1)
        if ".pdf" in re.sub(r"https?://\S+", "", line).lower()
    ]


def check_ids(docs):
    defined = {
        match.group(1)
        for text in docs.values()
        for line in text.splitlines()
        if (match := DEFINITION.match(line))
    }
    problems = []
    for path, text in docs.items():
        for number, line in enumerate(text.splitlines(), 1):
            for match in ID.finditer(line):
                name = match.group().removesuffix("-*")
                if name.endswith("-ID"):  # placeholder in templates
                    continue
                is_family = match.group(1) is not None
                if name in defined or (is_family and any(d.startswith(f"{name}-") for d in defined)):
                    continue
                problems.append(f"{path.name}:{number}: {match.group()} is not defined in any catalog")
    return problems


def main():
    docs = {path: path.read_text(encoding="utf-8") for path in sorted(SKILL.rglob("*.md"))}
    problems = [
        *check_frontmatter(docs[SKILL / "SKILL.md"]),
        *check_files(docs),
        *check_sources(docs),
        *check_ids(docs),
    ]
    print("\n".join(problems) or f"ok: {len(docs)} files")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
