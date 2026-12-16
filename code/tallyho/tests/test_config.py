from pathlib import Path

import pytest

from tallyho.config import Config, ConfigError, load_config


def write(tmp_path: Path, text: str) -> Path:
    p = tmp_path / "tallyho.toml"
    p.write_text(text, encoding="utf-8")
    return p


def test_defaults_without_a_file() -> None:
    assert load_config(None) == Config()


def test_reads_settings(tmp_path: Path) -> None:
    cfg = load_config(write(tmp_path, '[tallyho]\ntop = 3\nignore = ["/static/*"]\n'))
    assert cfg.top == 3
    assert cfg.ignore == ("/static/*",)


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("[tallyho]\ntop = 0\n", "must be a whole number"),
        ("[tallyho]\ntop = true\n", "must be a whole number"),
        ("[tallyho]\ntopp = 3\n", "unknown setting"),
        ("[tallyho\n", "not valid TOML"),
    ],
)
def test_bad_config(tmp_path: Path, text: str, message: str) -> None:
    with pytest.raises(ConfigError, match=message):
        load_config(write(tmp_path, text))
