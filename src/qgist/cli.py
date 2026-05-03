import typer

app = typer.Typer(
    name="qgist",
    help="QuantGist CLI — macro event data in your terminal.",
    add_completion=False,
    rich_markup_mode="rich",
)

# Import commands so they register themselves on `app`
from qgist.commands import config, events, export, status  # noqa: E402, F401


def main() -> None:
    app()


if __name__ == "__main__":
    main()
