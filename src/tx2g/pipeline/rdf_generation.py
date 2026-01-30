"""RDF generation stage."""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

import rdflib


class RdfArtifact(dict):
    """Metadata about generated RDF artifacts."""


def generate_rdf(triples: Iterable[dict], output_path: Path) -> RdfArtifact:
    """Generate RDF graph (Turtle) from mapped triples."""

    # TODO: implement actual RDF triple creation from mapped triples.
    graph = rdflib.Graph()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    graph.serialize(destination=str(output_path), format="turtle")
    return {"path": str(output_path), "triples": 0}
