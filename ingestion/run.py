"""CLI entrypoint for the batch ingestion pipeline.

TODO (Buổi 7): Hoàn thiện CLI:
  python -m ingestion.run --source {orders|payments|all} --date YYYY-MM-DD
"""

from __future__ import annotations

import click


@click.command()
@click.option(
    "--source",
    type=click.Choice(["orders", "payments", "all"]),
    required=True,
    help="Data source to ingest.",
)
@click.option(
    "--date",
    "run_date",
    required=True,
    help="Target date in YYYY-MM-DD format.",
)
def main(source: str, run_date: str) -> None:
    """Run batch ingestion for the specified source and date."""
    raise NotImplementedError(f"TODO (Buổi 7): Implement CLI run for {source} on {run_date}")


if __name__ == "__main__":
    main()
