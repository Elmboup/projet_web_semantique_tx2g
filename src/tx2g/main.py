"""Entry point for programmatic usage."""

from __future__ import annotations

from pathlib import Path

from .config import get_settings
from .logging import setup_logging
from .pipeline import run_pipeline


def main() -> None:
    """Run pipeline with default settings."""

    settings = get_settings()
    setup_logging(settings.log_level)
    run_pipeline(
        input_dir=Path(settings.input_dir),
        output_path=Path(settings.graph_path),
        mode=settings.mode,
    )


if __name__ == "__main__":
    main()
