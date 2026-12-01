"""Session 7 checks: CLI entrypoint and idempotency."""

from __future__ import annotations

from click.testing import CliRunner

from ingestion.run import main


def test_cli_help_shows_options() -> None:
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "--source" in result.output
    assert "--date" in result.output
