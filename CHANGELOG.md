# Changelog

## v0.1.0 — 2026-05-03

Initial release.

### Added
- `qgist events [today|week]` — Rich table of upcoming events with impact color coding
- `qgist events --symbol`, `--country`, `--impact`, `--json` flags
- `qgist config set/get/show` — API key management in `~/.config/qgist/config.toml`
- `qgist export <keyword>` — CSV/JSON export of historical events with `--from`/`--to`/`--output` options
- `qgist status` — connection check, masked API key, plan info, rate limit remaining
- `QUANTGIST_API_KEY` environment variable support (overrides config file)
