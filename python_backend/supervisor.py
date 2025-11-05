from python_backend import repo_mapper, analyzer, docgenie

def run_pipeline(repo_url):
    repo_dir = repo_mapper.clone_repo(repo_url)
    files = repo_mapper.generate_file_tree(repo_dir)
    results = [analyzer.analyze_python_file(os.path.join(repo_dir, f)) for f in files if f.endswith(".py")]
    doc_path = docgenie.write_markdown("outputs", os.path.basename(repo_url), f"Analyzed {len(results)} files.")
    return doc_path
