"""Command-line interface."""

import click


@click.command()
@click.version_option()
def main() -> None:
    """SSB Libtest21."""


if __name__ == "__main__":
    main(prog_name="ssb-libtest21")  # pragma: no cover
