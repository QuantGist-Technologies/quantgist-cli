# Changelog

## v0.1.0 — 2026-06-28

First PyPI release as **`qgist-cli`** (provides the `qgist` command).

### Notes
- Requires `quantgist>=0.7.1` (the SDK release that matches the current API: optional
  country/currency, string-valued forecast/previous/actual, header-based rate limit).
- `events` tolerates events with no country; `export` caps at the API's 100/page limit and
  exports the `symbols` column. Get a free key at https://quantgist.com.

### Added
- `qgist events [today|week]` — Rich table of upcoming events with impact color coding
- `qgist events --symbol`, `--country`, `--impact`, `--json` flags
- `qgist config set/get/show` — API key management in `~/.config/qgist/config.toml`
- `qgist export <keyword>` — CSV/JSON export of historical events with `--from`/`--to`/`--output` options
- `qgist status` — connection check, masked API key, plan info, rate limit remaining
- `QUANTGIST_API_KEY` environment variable support (overrides config file)
