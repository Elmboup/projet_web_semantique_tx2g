"""Named Entity Recognition stage."""

from __future__ import annotations

from collections.abc import Iterable


class EntitySpan(dict):
    """Lightweight entity span representation."""


def extract_entities(texts: Iterable[str], mode: str = "rules") -> list[EntitySpan]:
    """Extract entities from texts.

    Args:
        texts: Input text segments.
        mode: rules or llm.
    """

    # TODO: implement rule-based NER; LLM mode stub.
    _ = mode
    return []
