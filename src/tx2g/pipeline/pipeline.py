"""End-to-end pipeline runner."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .ner import extract_entities
from .ontology_mapping import map_to_ontology
from .preprocessing import load_texts, preprocess
from .rdf_generation import generate_rdf
from .relation_extraction import extract_relations


def run_pipeline(input_dir: Path, output_path: Path, mode: str) -> dict[str, Any]:
    """Run the pipeline and return artifact metadata."""

    texts = preprocess(load_texts(input_dir))
    entities = extract_entities(texts, mode=mode)
    relations = extract_relations(entities, mode=mode)
    triples = map_to_ontology(relations)
    artifact = generate_rdf(triples, output_path)
    return artifact
