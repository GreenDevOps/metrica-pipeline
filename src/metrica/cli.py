from pathlib import Path

import typer
from rich import print

app = typer.Typer(
    help="Metrica Pipeline",
    no_args_is_help=True,
)


@app.command()
def version() -> None:
    """Show application version."""
    from metrica import __version__

    print(f"[green]metrica-pipeline[/green] v{__version__}")


@app.command()
def init() -> None:
    """Create project directories."""

    directories = (
        "archive",
        "storage",
        "cache",
        "logs",
        "config",
        "tests",
    )

    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"[cyan]created[/cyan] {directory}")

    print("\n[green]Project initialized.[/green]")


if __name__ == "__main__":
    app()
