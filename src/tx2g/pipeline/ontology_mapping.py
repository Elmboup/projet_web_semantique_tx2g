"""Ontology mapping stage."""

from __future__ import annotations

from collections.abc import Iterable


class MappedTriple(dict):
    """Lightweight mapped triple representation."""


def map_to_ontology(relations: Iterable[dict]) -> list[MappedTriple]:
    """Map extracted relations to ontology terms.

    Args:
        relations: Extracted relations.
    """

    # TODO: implement mapping to target ontology (e.g., schema.org, DBpedia).
    _ = relations
    return []
