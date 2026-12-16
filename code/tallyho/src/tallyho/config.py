"""Load settings from a tallyho.toml file."""

import logging
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

log = logging.getLogger(__name__)


def default_locations() -> tuple[Path, ...]:
    """Where to look for a config file, first match wins (computed at call time)."""
    return (Path("tallyho.toml"), Path.home() / ".config" / "tallyho" / "config.toml")


class ConfigError(Exception):
    """The config file exists but is wrong."""


@dataclass(frozen=True, slots=True)
class Config:
    top: int = 5
    ignore: tuple[str, ...] = ()
    cache: bool = True
    cache_path: Path = field(default_factory=lambda: Path.home() / ".cache" / "tallyho.sqlite3")
    timeout: float = 10.0


def find_config(explicit: Path | None = None) -> Path | None:
    """Return the config file to use, or None to run on defaults."""
    if explicit is not None:
        return explicit
    for candidate in default_locations():
        if candidate.is_file():
            return candidate
    return None


def load_config(path: Path | None) -> Config:
    """Read a TOML file into a Config. Missing keys keep their defaults."""
    if path is None:
        log.debug("no config file; using defaults")
        return Config()
    try:
        with path.open("rb") as f:  # tomllib wants bytes
            data = tomllib.load(f)
    except FileNotFoundError:
        raise ConfigError(f"config file not found: {path}") from None
    except tomllib.TOMLDecodeError as e:
        raise ConfigError(f"{path} is not valid TOML: {e}") from e
    log.debug("loaded config from %s", path)
    section = data.get("tallyho", {})
    unknown = set(section) - {"top", "ignore", "cache", "cache_path", "timeout"}
    if unknown:
        raise ConfigError(f"unknown setting(s) in {path}: {', '.join(sorted(unknown))}")
    defaults = Config()
    top = section.get("top", defaults.top)
    if isinstance(top, bool) or not isinstance(top, int) or top < 1:
        raise ConfigError(f"'top' must be a whole number >= 1, got {top!r}")
    return Config(
        top=top,
        ignore=tuple(section.get("ignore", defaults.ignore)),
        cache=bool(section.get("cache", defaults.cache)),
        cache_path=Path(section.get("cache_path", defaults.cache_path)).expanduser(),
        timeout=float(section.get("timeout", defaults.timeout)),
    )
