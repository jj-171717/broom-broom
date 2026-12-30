"""Optional independent syntax and physical-line check using tree-sitter."""
from pathlib import Path
import tree_sitter_c_sharp
from tree_sitter import Language, Parser

PARSER = Parser(Language(tree_sitter_c_sharp.language()))
ROOT = Path(__file__).resolve().parents[1] / "unity"


def walk(node):
    yield node
    for child in node.named_children:
        yield from walk(child)


def check_method(method):
    lines = method.text.decode().splitlines()
    counted = [line for line in lines if line.strip() not in ("{", "}")]
    if len(counted) > 15:
        raise ValueError(f"Long method at {method.start_point}")
    starts = [node.start_point.row for node in walk(method) if node.type.endswith("_statement")]
    if len(starts) != len(set(starts)):
        raise ValueError(f"Stacked statements at {method.start_point}")


def check_file(path):
    tree = PARSER.parse(path.read_bytes())
    if tree.root_node.has_error:
        raise SyntaxError(path)
    methods = [node for node in walk(tree.root_node) if node.type == "method_declaration"]
    for method in methods:
        check_method(method)
    return len(methods)


if __name__ == "__main__":
    print("C# methods parsed and checked", sum(check_file(path) for path in ROOT.rglob("*.cs")))
