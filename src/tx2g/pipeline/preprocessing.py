"""Text preprocessing stage."""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path


def load_texts(input_dir: Path) -> Iterable[str]:
    """Load raw text files from a directory."""

    # TODO: implement robust file discovery and encoding handling.
    for path in sorted(input_dir.glob("*.txt")):
        yield path.read_text(encoding="utf-8")


def preprocess(texts: Iterable[str]) -> list[str]:
    """Normalize and clean texts."""

    # TODO: implement normalization, sentence splitting, etc.
    return [text.strip() for text in texts if text.strip()]
