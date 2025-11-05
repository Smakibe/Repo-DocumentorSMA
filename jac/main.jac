# project.jac

walker start {
    print(" Repo Documenter Jac system starting...");
}

node Repo {
    has url: str;
    has name: str;
    has summary: str;
}

node File {
    has path: str;
    has content: str;
}

node Function {
    has name: str;
    has calls: list;
}

# Repo Mapper Agent

walker repo_mapper {
    has repo_url: str;  # Store the repository URL

    can clone_repo {
        py import git, tempfile  # Import GitPython and tempfile

        # Define the Python function inside Jac
        py """
def clone_repo(repo_url):
    try:
        tempdir = tempfile.mkdtemp()  # Create a temporary directory
        git.Repo.clone_from(repo_url, tempdir)  # Clone the repo
        return f" Repo cloned successfully to: {tempdir}"
    except Exception as e:
        return f"Error cloning repo: {str(e)}"
""
        # Call the Python function from Jac
        result_msg = py.call("clone_repo", repo_url)

        # Use Jac's log() to ensure visible output in the console
        log(result_msg)

        # Return the message so it can be used programmatically if needed
        return result_msg
    }
}


# 2️ Code Analyzer Agent
walker code_analyzer {
    can analyze {
        print(" Analyzing code structure...")
    }
}

# 3️ DocGenie Agent
walker doc_genie {
    can generate_doc {
        print(" Generating documentation file...")
    }
}

# 4️ Code Genius (Supervisor)
walker code_genius {
    can orchestrate {
        print(" Starting orchestration...")
        repo_mapper::clone_repo
        code_analyzer::analyze
        doc_genie::generate_doc
        print(" Documentation complete!")
    }
}
spawn repo_mapper("https://github.com/openai/jaclang").clone_repo;