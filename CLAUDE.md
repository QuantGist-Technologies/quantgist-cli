# CLAUDE.md — quantgist-cli

**Layer:** L1 Open Source · **Tentpole:** T2 SDK  
**PyPI package name:** `qgist`  
**Binary name:** `qgist`  
**Target:** Python 3.10+, macOS / Linux / Windows

---

## Purpose

Command-line tool for traders and developers who want quick terminal access to QuantGist data, event exports, and configuration. Drives discovery from developer-focused communities (HN, Reddit, Twitter/X).

## Aha moment
> "`qgist events today` — I see today's high-impact events right in my terminal."

---

## Commands (for development)

```bash
uv sync
uv run qgist --help
uv run qgist events today
uv run pytest
uv run ruff check src/
```

## Package structure

```
quantgist-cli/
├── src/
│   └── qgist/
│       ├── __init__.py
│       ├── cli.py           # Typer app root — entry point
│       ├── commands/
│       │   ├── events.py    # qgist events [today|week|--from --to]
│       │   ├── export.py    # qgist export [csv|json|parquet]
│       │   ├── config.py    # qgist config set/get (API key, timezone)
│       │   └── status.py    # qgist status (API health, rate limit remaining)
│       ├── api.py           # thin wrapper around quantgist Python SDK
│       ├── output.py        # rich table/json/csv formatters
│       └── config_store.py  # ~/.config/qgist/config.toml
├── tests/
├── pyproject.toml
├── README.md
└── CHANGELOG.md
```

---

## CLI design rules

- Built with **Typer** (Click wrapper) — declarative, auto-generates `--help`
- Output formatting via **Rich** (tables, colors, progress bars)
- Default output: pretty Rich table. `--json` flag: raw JSON. `--csv` flag: CSV
- API key: read from `QUANTGIST_API_KEY` env var, then `~/.config/qgist/config.toml`
- Timezone: user-configured, defaults to system local, stored in config
- All commands must work offline-ish: `qgist config get` never makes network calls

## Key commands to implement (v0.1)

```
qgist events today                     # today's events, rich table
qgist events today --json              # raw JSON
qgist events today --symbol XAUUSD    # filter by symbol impact
qgist events week                      # current week
qgist events --from 2024-01-01 --to 2024-01-31  # date range
qgist export nfp --from 2020-01-01    # export NFP history as CSV
qgist config set api-key qg_live_...
qgist config set timezone UTC
qgist status                           # show rate limit, plan, API health
```

---

## Publishing

```bash
uv build
uv publish   # uploads to PyPI as `qgist`
```

Install: `pip install qgist` or `uv tool install qgist`
