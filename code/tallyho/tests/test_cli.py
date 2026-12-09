import json
from pathlib import Path

import pytest

from tallyho.cli import main


def test_text_output(
    sample_log: Path, no_user_config: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main([str(sample_log), "--no-cache"]) == 0
    out = capsys.readouterr().out
    assert "2,610 requests" in out


def test_json_output(
    sample_log: Path, no_user_config: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main([str(sample_log), "--json", "-n", "2"]) == 0
    data = json.loads(capsys.readouterr().out)
    summary = data[str(sample_log)]
    assert summary["statuses"]["500"] == 60
    assert len(summary["top_paths"]) == 2


def test_cache_hit_gives_same_answer(
    sample_log: Path, no_user_config: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    main([str(sample_log), "--json"])
    first = capsys.readouterr().out
    main([str(sample_log), "--json"])
    assert capsys.readouterr().out == first
    assert (no_user_config / ".cache" / "tallyho.sqlite3").exists()


def test_missing_file_is_an_error_not_a_crash(
    no_user_config: Path, caplog: pytest.LogCaptureFixture
) -> None:
    assert main(["nope.log"]) == 1
    assert "No such file" in caplog.text


def test_bad_config_exits_2(no_user_config: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (no_user_config / "tallyho.toml").write_text("[tallyho]\ntop = -1\n", encoding="utf-8")
    assert main(["whatever.log"]) == 2
