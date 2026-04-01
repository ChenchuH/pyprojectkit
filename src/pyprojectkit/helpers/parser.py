import typer

app = typer.Typer()

def create(name: str = typer.Argument(..., help="Creates repo structure")):
    print(f"Creating {name}")

def delete(name: str = typer.Argument(..., help = "deletes the repo structure created")):
    print(f"Deleting {name}")

app.command()(create)
app.command()(delete)


if __name__ == "__main__":
    app()