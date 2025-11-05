from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from python_backend import repo_mapper, code_analyzer, docgenie
import os

app = FastAPI(title="Repo Documenter Web UI")

# Paths
templates = Jinja2Templates(directory="python_backend/templates")
app.mount("/static", StaticFiles(directory="python_backend/static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyze", response_class=HTMLResponse)
async def analyze(request: Request, repo_url: str = Form(...)):
    try:
        print(f" Analyzing repo: {repo_url}")

        # 1️ Clone repo
        local_path = repo_mapper.clone_repo(repo_url)
        if not local_path:
            return templates.TemplateResponse(
                "index.html",
                {"request": request, "error": "Failed to clone repository."},
            )

        # 2️ Analyze code
        analysis_data = code_analyzer.analyze_repo(local_path)

        # 3️ Generate Markdown
        markdown_content = "# Repository Documentation\n\n"
        markdown_content += f"**Repository URL:** {repo_url}\n\n"
        markdown_content += "```mermaid\ngraph TD\n"

        for r in analysis_data or []:
            if not r or not r.get("parsed"):
                continue
            filename = os.path.basename(r["file"])
            markdown_content += f"    {filename} --> Parsed_OK\n"

        markdown_content += "```\n\n"
        markdown_content += "## Files Processed\n"

        for r in analysis_data or []:
            if not r:
                continue
            file_path = r.get("file", "Unknown file")
            parsed_status = "Parsed" if r.get("parsed") else "Skipped"
            markdown_content += f"- {file_path}: {parsed_status}\n"

        # Save documentation
        output_path = docgenie.write_markdown("outputs", "analyzed_repo", markdown_content)
        return templates.TemplateResponse(
            "index.html",
            {"request": request, "success": f"Documentation generated: {output_path}"},
        )

    except Exception as e:
        return templates.TemplateResponse(
            "index.html",
            {"request": request, "error": str(e)},
        )
