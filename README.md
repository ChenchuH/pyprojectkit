

Simple CLI tool that builds the following to use pre-made for a python project

to use: pyprojectkit <project_name>

```
my_project/
├── pyproject.toml
├── README.md
├── .gitignore
├── src/
│   └── my_project/
│       ├── __init__.py
│       └── main.py
├── tests/
│   └── test_main.py
└── .venv/

```

```
pip uninstall pyprojectkit -y

pip install -e .
```