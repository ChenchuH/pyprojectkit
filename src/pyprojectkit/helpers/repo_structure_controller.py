import os

def repo_construction(project_name: str):
    if not os.path.exists(project_name):
        os.mkdir(project_name)
        print(f"function is running")
    else:
        print(f"project already exists in parent directory")

def repo_destructor(project_name: str):
    if os.path.exists(project_name):
        os.rmdir(project_name)
        print(f"function is running")
    else:
        print(f"repo is not in the parent directory")

#repo_construction("test_folder")
repo_destructor("test_folder")