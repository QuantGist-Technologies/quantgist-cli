"""qgist config set <key> <value> | qgist config get <key> | qgist config show"""
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from qgist.cli import app
from qgist.config_store import get_value, load_config, set_value

console = Console()

config_app = typer.Typer(help="Manage qgist configuration.")
app.add_typer(config_app, name="config")


@config_app.command("set")
def config_set(
    key: str = typer.Argument(..., help="Config key (e.g. api-key, timezone)"),
    value: str = typer.Argument(..., help="Value to set"),
) -> None:
    """Set a config value."""
    set_value(key, value)
    console.print(f"[green]✓[/] Set [bold]{key}[/] = {value!r}")


@config_app.command("get")
def config_get(
    key: str = typer.Argument(..., help="Config key to retrieve"),
) -> None:
    """Get a single config value."""
    val = get_value(key)
    if val is None:
        console.print(f"[yellow]Not set:[/] {key}")
        raise typer.Exit(1)
    console.print(val)


@config_app.command("show")
def config_show() -> None:
    """Show all current config values."""
    cfg = load_config()
    if not cfg:
        console.print("[dim]No config found. Run: qgist config set api-key <your-key>[/]")
        return
    table = Table(title="qgist config", show_header=True)
    table.add_column("Key", style="cyan")
    table.add_column("Value")
    for k, v in cfg.items():
        display = "****" + str(v)[-4:] if "key" in k else str(v)
        table.add_row(k, display)
    console.print(table)
