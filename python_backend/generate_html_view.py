import os

# Path to your Markdown file
md_path = "outputs/requests/docs.md"
html_path = "outputs/requests/docs.html"

if not os.path.exists(md_path):
    print(" Markdown file not found:", md_path)
    exit()

with open(md_path, "r", encoding="utf-8") as f:
    md_content = f.read()

# Extract Mermaid code block
start = md_content.find("```mermaid")
end = md_content.find("```", start + 3)

if start == -1 or end == -1:
    print(" No Mermaid diagram found in docs.md")
    exit()

mermaid_code = md_content[start + len("```mermaid"):end].strip()

# Create a simple HTML viewer
html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Repo Diagram - requests</title>
    <script type="module">
        import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
        mermaid.initialize({{ startOnLoad: true }});
    </script>
    <style>
        body {{
            font-family: Arial, sans-serif;
            padding: 30px;
            background: #fafafa;
        }}
        pre {{
            background: #f5f5f5;
            padding: 1em;
            border-radius: 10px;
        }}
    </style>
</head>
<body>
    <h1> Repository Structure (requests)</h1>
    <div class="mermaid">
{mermaid_code}
    </div>
</body>
</html>
"""

os.makedirs(os.path.dirname(html_path), exist_ok=True)
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_template)

print(f" HTML file created successfully: {html_path}")
