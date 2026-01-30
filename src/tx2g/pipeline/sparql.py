"""SPARQL querying utilities."""

from __future__ import annotations

from pathlib import Path

import rdflib


def load_graph(path: Path) -> rdflib.Graph:
    """Load an RDF graph from Turtle file."""

    graph = rdflib.Graph()
    graph.parse(str(path), format="turtle")
    return graph


def run_query(graph: rdflib.Graph, query: str) -> list[dict]:
    """Run a SPARQL query against the graph."""

    # TODO: implement structured results transformation.
    results = graph.query(query)
    return [dict(row) for row in results]
