import os, json

def write_markdown(output_dir, repo_name, content):
    os.makedirs(os.path.join("outputs", repo_name), exist_ok=True)
    path = os.path.join("outputs", repo_name, "docs.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Project Documentation\n\n")
        f.write(content)
    return path

def generate_docs(analysis_data, output_path):
    """Convert analysis data to markdown and write it."""
    repo_name = os.path.basename(os.path.dirname(output_path))
    lines = [f"# Repository: {repo_name}\n"]

    for fdata in analysis_data.get("files", []):
        lines.append(f"## File: `{os.path.basename(fdata['file'])}`\n")
        if not fdata["symbols"]:
            lines.append("_No symbols found._\n")
            continue
        for sym in fdata["symbols"]:
            lines.append(f"- **{sym['type'].capitalize()}**: `{sym['name']}`")
        lines.append("\n")

    markdown = "\n".join(lines)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(markdown)
    return output_path
