from tree_sitter import Language, Parser
import os, json

# --- Build or load the Tree-sitter parser ---
LANG_PATH = os.path.join("python_backend", "build", "my-languages.so")
PY_LANGUAGE = Language(LANG_PATH, "python")

def extract_symbols(code):
    """Extract function and class names from Python code using Tree-sitter."""
    parser = Parser()
    parser.set_language(PY_LANGUAGE)
    tree = parser.parse(bytes(code, "utf8"))
    root = tree.root_node

    symbols = {"classes": [], "functions": []}

    def walk(node):
        if node.type == "class_definition":
            name = node.child_by_field_name("name")
            if name:
                symbols["classes"].append(name.text.decode("utf-8"))
        elif node.type == "function_definition":
            name = node.child_by_field_name("name")
            if name:
                symbols["functions"].append(name.text.decode("utf-8"))
        for child in node.children:
            walk(child)

    walk(root)
    return symbols


def analyze_python_file(filepath):
   import os

def analyze_repo(repo_path):
    """Walk through repo and analyze all Python files."""
    all_results = []
    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                filepath = os.path.join(root, file)
                result = analyze_python_file(filepath)
                all_results.append(result)
    return all_results

