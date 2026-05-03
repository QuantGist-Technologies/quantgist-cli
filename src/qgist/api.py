import os
from functools import lru_cache

from quantgist import QuantGistClient

from qgist.config_store import load_config


@lru_cache(maxsize=1)
def get_client() -> QuantGistClient:
    cfg = load_config()
    api_key = os.environ.get("QUANTGIST_API_KEY") or cfg.get("api_key", "")
    if not api_key:
        import typer
        typer.echo(
            "No API key found. Run: qgist config set api-key <your-key>\n"
            "Or set QUANTGIST_API_KEY environment variable.",
            err=True,
        )
        raise typer.Exit(1)
    return QuantGistClient(api_key=api_key)
