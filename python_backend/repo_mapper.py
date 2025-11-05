import git, tempfile, os

def clone_repo(url):
    tempdir = tempfile.mkdtemp()
    git.Repo.clone_from(url, tempdir)
    return tempdir

def generate_file_tree(repo_dir):
    file_tree = []
    for root, dirs, files in os.walk(repo_dir):
        if ".git" in dirs:
            dirs.remove(".git")
        for f in files:
            file_tree.append(os.path.relpath(os.path.join(root, f), repo_dir))
    return file_tree
