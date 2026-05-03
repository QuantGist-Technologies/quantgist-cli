import tomllib
import tomli_w
from pathlib import Path

_CONFIG_PATH = Path.home() / ".config" / "qgist" / "config.toml"


def load_config() -> dict:
    if not _CONFIG_PATH.exists():
        return {}
    with open(_CONFIG_PATH, "rb") as f:
        return tomllib.load(f)


def save_config(config: dict) -> None:
    _CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(_CONFIG_PATH, "wb") as f:
        tomli_w.dump(config, f)


def set_value(key: str, value: str) -> None:
    cfg = load_config()
    cfg[key.replace("-", "_")] = value
    save_config(cfg)


def get_value(key: str) -> str | None:
    return load_config().get(key.replace("-", "_"))
