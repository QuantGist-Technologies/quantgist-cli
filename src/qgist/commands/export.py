"""qgist export <event-name> --from <date> --to <date> [--format csv|json]"""
import csv
import io
import json
import sys
from datetime import date
from typing import Optional

import typer
from rich.console import Console

from qgist.cli import app
from qgist.api import get_client

console = Console()


@app.command("export")
def export_cmd(
    event_name: str = typer.Argument(..., help="Event keyword to filter (e.g. nfp, cpi)"),
    from_date: Optional[str] = typer.Option(None, "--from", help="Start date YYYY-MM-DD"),
    to_date: Optional[str] = typer.Option(None, "--to", help="End date YYYY-MM-DD"),
    fmt: str = typer.Option("csv", "--format", "-f", help="Output format: csv | json"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="Output file path (default: stdout)"),
) -> None:
    """Export historical event data to CSV or JSON."""
    client = get_client()

    # The API caps per_page at 100; pagination is not yet implemented in v0.1.
    response = client.get_events(
        from_date=from_date or "2020-01-01",
        to_date=to_date or str(date.today()),
        limit=100,
    )

    # filter by keyword in title
    keyword = event_name.lower()
    filtered = [e for e in response.data if keyword in e.title.lower()]

    if not filtered:
        Console(stderr=True).print(f"[yellow]No events found matching '{event_name}'[/]")
        raise typer.Exit(1)

    out = sys.stdout if not output else open(output, "w", newline="")

    try:
        if fmt == "json":
            json.dump([e.model_dump() for e in filtered], out, default=str, indent=2)
            if output:
                console.print(f"[green]✓[/] Exported {len(filtered)} events to {output}")
        else:
            writer = csv.DictWriter(
                out,
                fieldnames=[
                    "id", "release_time", "title", "country", "currency",
                    "impact", "forecast", "previous", "actual", "surprise_score",
                    "symbols", "event_type", "source",
                ],
                extrasaction="ignore",  # model has more fields than we export
            )
            writer.writeheader()
            for e in filtered:
                row = e.model_dump()
                row["symbols"] = ",".join(row.get("symbols") or [])
                writer.writerow(row)
            if output:
                console.print(f"[green]✓[/] Exported {len(filtered)} events to {output}")
    finally:
        if output:
            out.close()
