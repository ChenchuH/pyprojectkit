import venv
import os
from pathlib import Path

def repo_construction(project_name: str):
    root = Path(project_name)

    if root.exists():
        print("project already exists in parent directory")
        return

    (root / "src" / project_name / "helpers").mkdir(parents=True)
    (root / "tests").mkdir()

    files = [
        root / "README.md",
        root / ".gitignore",
        root / "src" / project_name / "__init__.py",
        root / "src" / project_name / "main.py",
        root / "src" / project_name / "helpers" / "__init__.py",
        root / "tests" / "test_main.py",
    ]

    for file in files:
        file.touch()
    print("function is running")

    
def repo_destructor(project_name: str):
    if os.path.exists(project_name):
        os.rmdir(project_name)
        print(f"function is running")
    else:
        print(f"repo is not in the parent directory")


#repo_construction("test_folder")
#repo_destructor("test_folder")