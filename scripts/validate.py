"""Offline checks for this repository's simple Markdown and Allman C# layout."""
import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METHOD = re.compile(r"^\s*(?:\w+\s+)+\w+\([^;]*$")
STRINGS = re.compile(r'"(?:\\.|[^"\\])*"')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_header(source):
    fields = source.split("---\n", 2)
    require(len(fields) == 3 and not fields[0], "Missing YAML boundaries")
    lines = fields[1].splitlines()
    require(len(lines) == 2, "Expected name and description")
    require(lines[0] == "name: mobile-racing-art", "Incorrect skill name")
    require(lines[1].startswith("description: Use when "), "Missing trigger")
    require(30 < len(lines[1]) < 1024, "Check description length")
    require(len(fields[2].split()) <= 550, "Move details to references")


def method_end(lines, start):
    opening = start + 1
    while opening < len(lines) and lines[opening].strip() != "{":
        opening += 1
    depth = 1
    for end in range(opening + 1, len(lines)):
        depth += lines[end].count("{") - lines[end].count("}")
        if depth == 0:
            return end
    raise ValueError(f"Unmatched braces after L{start+1}")


def check_csharp(lines):
    clean = [STRINGS.sub('""', line).split("//")[0] for line in lines]
    for index, line in enumerate(clean):
        require(line.count(";") <= 1, f"Multiple statements L{index+1}")
        if not METHOD.fullmatch(line) or line.strip().startswith("if "):
            continue
        end = method_end(clean, index)
        counted = [row for row in lines[index:end] if row.strip() not in ("{", "}")]
        require(len(counted) <= 15, f"Long method {line}")


def check_source(source, language):
    if language == "cs":
        check_csharp(source.splitlines())
        return
    tree = ast.parse(source)
    seen = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            require(node.end_lineno - node.lineno < 15, f"Long function {node.name}")
        if isinstance(node, ast.stmt):
            require(node.lineno not in seen, f"Multiple statements L{node.lineno}")
            seen.add(node.lineno)


def check_links(path):
    for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if target.startswith(("https://", "#")):
            continue
        destination = (path.parent / target.split("#")[0]).resolve()
        require(destination.is_relative_to(ROOT) and destination.is_file(), f"Broken {target}")


def check_look(brief):
    visible = re.sub(r"<!--.*?-->|```.*?```", "", brief, flags=re.S)
    parts = visible.split("## Must read at phone size\n", 1)
    require(len(parts) == 2, "Vehicle brief needs a phone-size look list")
    features = re.findall(r"^- \[[ x]\] ", re.split(r"\n#{1,6} ", parts[1])[0], re.M)
    require(3 <= len(features) <= 6, "Name three to six features that must read")


def validate():
    check_header((ROOT / "SKILL.md").read_text())
    check_look((ROOT / "briefs" / "coupe.md").read_text())
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or "raw" in path.parts:
            continue
        if path.suffix == ".md":
            check_links(path)
        if path.suffix in (".cs", ".py"):
            check_source(path.read_text(), path.suffix[1:])
        if path.suffix == ".asmdef":
            require(json.loads(path.read_text()).get("name"), f"Invalid {path}")
    for folder in ("Runtime", "Tests/EditMode", "Tests/PlayMode"):
        require(any((ROOT / "unity" / folder).glob("*.cs")), f"Missing {folder}")
    print("PASS skill header, local links, source layout and Unity assemblies")


if __name__ == "__main__":
    validate()
