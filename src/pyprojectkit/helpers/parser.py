import typer
from pyprojectkit.helpers.repo_structure_controller import repo_construction
app = typer.Typer()

def create(name: str = typer.Argument(..., help="Creates repo structure")):
    repo_construction(name)
    print(f"Creating {name}")

def delete(name: str = typer.Argument(..., help = "deletes the repo structure created")):
    print(f"Deleting {name}")

app.command()(create)
app.command()(delete)


if __name__ == "__main__":
    app()