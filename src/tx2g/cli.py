"""Command-line interface for tx2g."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import click
import typer

from .config import get_settings
from .logging import setup_logging
from .pipeline import run_pipeline

app = typer.Typer(no_args_is_help=True, rich_markup_mode=None)


@app.command()
def run(
    input: Annotated[
        Path,
        typer.Option(
            ...,
            "--input",
            help="Input directory of .txt",
            flag_value=click.core.UNSET,
        ),
    ],
    output: Annotated[
        Path,
        typer.Option(
            ...,
            "--output",
            help="Output TTL path",
            flag_value=click.core.UNSET,
        ),
    ],
    mode: Annotated[
        str,
        typer.Option(
            "rules",
            "--mode",
            help="rules or llm",
            flag_value=click.core.UNSET,
        ),
    ],
) -> None:
    """Run the Text -> KG pipeline."""

    settings = get_settings()
    setup_logging(settings.log_level)

    if mode not in {"rules", "llm"}:
        raise typer.BadParameter("mode must be rules or llm")

    artifact = run_pipeline(input_dir=input, output_path=output, mode=mode)
    typer.echo(f"RDF generated: {artifact['path']} (triples={artifact['triples']})")
