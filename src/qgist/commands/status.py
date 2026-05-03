"""qgist status — show API health, rate limit, and plan info"""
import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from qgist.cli import app
from qgist.api import get_client
from qgist.config_store import get_value

console = Console()


@app.command("status")
def status_cmd() -> None:
    """Show API connection status, rate limit, and plan."""
    client = get_client()

    console.print("[dim]Checking QuantGist API...[/]")
    try:
        resp = client.get_events(limit=1)
    except Exception as e:
        console.print(f"[red]✗ API error:[/] {e}")
        raise typer.Exit(1)

    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column("Key", style="dim")
    table.add_column("Value", style="bold")

    table.add_row("Status", "[green]✓ Connected[/]")

    remaining = resp.meta.rate_limit_remaining
    if remaining is not None:
        color = "green" if remaining > 10 else "yellow" if remaining > 0 else "red"
        table.add_row("Rate limit remaining", f"[{color}]{remaining}[/]")

    api_key = get_value("api_key") or ""
    if api_key:
        masked = api_key[:12] + "****"
        table.add_row("API key", masked)

    table.add_row("API base", "https://api.quantgist.com/v1")

    console.print(Panel(table, title="qgist status", border_style="cyan"))
