"""Relation extraction stage."""

from __future__ import annotations

from collections.abc import Iterable


class Relation(dict):
    """Lightweight relation representation."""


def extract_relations(entities: Iterable[dict], mode: str = "rules") -> list[Relation]:
    """Extract relations between entities.

    Args:
        entities: Entity spans or objects.
        mode: rules or llm.
    """

    # TODO: implement rule patterns and dependency parsing.
    _ = mode
    _ = entities
    return []
