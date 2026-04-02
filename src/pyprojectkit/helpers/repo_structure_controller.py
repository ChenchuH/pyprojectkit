import os
from pathlib import Path
import venv

def repo_construction(project_name: str):
    if not os.path.exists(project_name):
        os.mkdir(project_name)
        #venv.create(".venv", with_pip=True)
        os.chdir(project_name)
        Path("README.md").touch()
        Path(".gitignore").touch()
        os.mkdir("src")
        os.chdir("src")
        os.mkdir(project_name)
        os.chdir(project_name)
        os.mkdir("helpers")
        os.chdir("helpers")
        Path("__init__.py").touch()
        os.chdir("..")
        Path("__init__.py").touch()
        Path("main.py").touch()
        os.chdir("..")
        os.chdir("..")
        os.mkdir("tests")
        os.chdir("tests")
        Path("test_main.py").touch()
        os.chdir("..")

        print(f"function is running")
    else:
        print(f"project already exists in parent directory")





def repo_destructor(project_name: str):
    if os.path.exists(project_name):
        os.rmdir(project_name)
        print(f"function is running")
    else:
        print(f"repo is not in the parent directory")

repo_construction("test_folder")
#repo_destructor("test_folder")