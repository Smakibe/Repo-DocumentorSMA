Repo Documenter (Jac + Python)

What this project does

Repo Documenter clones a public GitHub repository, analyzes its source code (Python and Jac are prioritized), constructs a basic Code Context Graph (CCG) that shows function/class relationships, and generates a readable Markdown documentation file at:

outputs/<repo_name>/docs.md


Quick start (local)

Prerequisites:

Git installed

Python 3.10+ installed


Open project folder in VS Code.

Create and activate virtual environment:

Mac/Linux:

python3 -m venv .venv
source .venv/bin/activate


Windows (PowerShell):

python -m venv .venv
.venv\Scripts\Activate.ps1


Install Python dependencies:

pip install --upgrade pip
pip install -r python_backend/requirements.txt

Run the server:

uvicorn python_backend.server:app --reload --port 8000


Open the API docs:
Visit http://127.0.0.1:8000/docs

Use the /analyze endpoint:

Click Try it out

Paste:

{"repo_url":"ENTER HERE"}


Click Execute

Open generated doc:

outputs/requests/docs.md


Project structure

repo-documenter/
├─ jac/                      # Jac walkers / demo agents
├─ python_backend/           # API and processing modules
│  ├─ server.py
│  ├─ repo_mapper.py
│  ├─ code_analyzer.py
│  └─ docgenie.py
├─ outputs/                  # Generated documentation files 
└─ README.md


How it works 

repo_mapper clones repo & returns file-tree

code_analyzer uses Tree-sitter to build a simple CCG

docgenie converts data to Markdown with a Mermaid diagram

Extending

Add more Tree-sitter grammars for other languages (Jac, JS, Go)

Improve symbol resolution (imports, qualified names)

Switch to background jobs for long-running analyses (RQ/Celery)

Troubleshooting

If tree_sitter building fails: install system build tools (build-essential on Linux, Xcode tools on macOS).

If jac CLI errors: ensure jaclang is installed in the same venv: pip install jaclang.

License
This project is released under the MIT License. See LICENSE for details.