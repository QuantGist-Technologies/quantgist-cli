"""qgist events [today|week] [--symbol] [--country] [--impact] [--json]"""
import json
from datetime import date, timedelta
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from qgist.cli import app
from qgist.api import get_client

console = Console()


@app.command("events")
def events_cmd(
    period: str = typer.Argument("today", help="today | week"),
    symbol: Optional[str] = typer.Option(None, "--symbol", "-s", help="Filter by symbol, e.g. XAUUSD"),
    country: Optional[str] = typer.Option(None, "--country", "-c", help="ISO country code, e.g. us"),
    impact: Optional[str] = typer.Option(None, "--impact", "-i", help="low | medium | high"),
    as_json: bool = typer.Option(False, "--json", help="Output raw JSON"),
) -> None:
    today = date.today()
    from_date = str(today)
    to_date = str(today if period == "today" else today + timedelta(days=6))

    client = get_client()
    response = client.get_events(
        from_date=from_date,
        to_date=to_date,
        symbol=symbol,
        country=country,
        impact=impact,  # type: ignore[arg-type]
    )

    if as_json:
        typer.echo(json.dumps([e.model_dump() for e in response.data], default=str))
        return

    table = Table(title=f"Events — {period}", show_lines=False)
    table.add_column("Time (UTC)", style="cyan", no_wrap=True)
    table.add_column("Impact", justify="center")
    table.add_column("Country", style="dim")
    table.add_column("Event")
    table.add_column("Forecast", justify="right", style="dim")
    table.add_column("Previous", justify="right", style="dim")
    table.add_column("Actual", justify="right")

    impact_colors = {"high": "[red]", "medium": "[yellow]", "low": "[green]"}

    for event in response.data:
        color = impact_colors.get(event.impact, "")
        table.add_row(
            event.release_time.strftime("%H:%M"),
            f"{color}{(event.impact or '').upper()}[/]",
            (event.country or "").upper(),
            event.title,
            str(event.forecast) if event.forecast is not None else "—",
            str(event.previous) if event.previous is not None else "—",
            str(event.actual) if event.actual is not None else "—",
        )

    console.print(table)
