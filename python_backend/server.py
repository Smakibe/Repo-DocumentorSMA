from fastapi import FastAPI
from pydantic import BaseModel
import os
from python_backend import repo_mapper, code_analyzer, docgenie

app = FastAPI(title="Jac Repo Documenter API", version="0.1.0")


# Define input model for POST request
class RepoInput(BaseModel):
    repo_url: str


@app.post("/analyze")
def analyze_repo(input: RepoInput):
    """Clone, analyze, and document the repository."""
    repo_url = input.repo_url
    print(f"Analyzing repository: {repo_url}")

    #  Clone repository
    local_path = repo_mapper.clone_repo(repo_url)
    if not local_path:
        return {"error": "Failed to clone repository."}

    #  Analyze repository structure
    analysis_data = code_analyzer.analyze_repo(local_path)

    #  Generate Markdown
    markdown_content = "# Repository Documentation\n\n"
    markdown_content += f"## Repository URL\n{repo_url}\n\n"
    markdown_content += "## Structure\n\n```mermaid\ngraph TD\n"

    for r in (analysis_data or []):
        if r and r.get("parsed"):
            filename = os.path.basename(r["file"])
            markdown_content += f"    {filename} --> Parsed_OK\n"

    markdown_content += "```\n\n## Files Processed\n"

    #  Safe iteration for file details
    for r in (analysis_data or []):
        if r is None:
            continue  # Skip None entries safely
        file_path = r.get("file", "Unknown file")
        parsed_status = "Parsed" if r.get("parsed") else "Skipped"
        markdown_content += f"- {file_path} : {parsed_status}\n"

    # Save documentation output
    output_path = docgenie.write_markdown("outputs", "analyzed_repo", markdown_content)

    # Return API response
    return {
        "message": "Analysis complete.",
        "repo": repo_url,
        "documentation_path": output_path
    }
