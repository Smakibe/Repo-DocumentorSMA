import os, sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from python_backend import repo_mapper, code_analyzer, docgenie

# Clone repository
repo_url = "https://github.com/psf/requests"

print(" Step 1: Cloning repository...")
local_path = repo_mapper.clone_repo(repo_url)
print(f" Repo cloned to: {local_path}")

#  Analyze code
print("\n Step 2: Analyzing code...")
try:
    analysis_data = code_analyzer.analyze_repo(local_path)
    print(" Code analysis complete.")
except Exception as e:
    print(" Error analyzing repository:", e)
    analysis_data = []

#  Generate documentation
print("\n Step 3: Generating documentation...")

markdown_content = "# Repository: requests\n\n"
markdown_content += "## Code Structure\n\n"
markdown_content += "```mermaid\n"
markdown_content += "graph TD\n"

for r in analysis_data or []:
    if not r or not isinstance(r, dict):
        continue
    if r.get("parsed") and (r.get("classes") or r.get("functions")):
        for c in r.get("classes", []):
            for f in r.get("functions", []):
                markdown_content += f"    Class_{c} --> Function_{f}\n"

for r in analysis_data or []:
    if not r or not isinstance(r, dict):
        continue
    if r.get("parsed"):
        filename = os.path.basename(r["file"])
        markdown_content += f"    {filename} --> Parsed_OK\n"

markdown_content += "```\n\n"
markdown_content += "## File Overview\n"

for r in analysis_data or []:
    if not r or not isinstance(r, dict):
        continue
    markdown_content += f"- {r['file']} : {'Parsed' if r.get('parsed') else 'Skipped'}\n"

output_path = docgenie.write_markdown("outputs", "requests", markdown_content)
print(" Documentation written to:", output_path)
