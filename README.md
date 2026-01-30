# tx2g-wikipedia

Pipeline local pour transformer des textes Wikipédia (.txt) en graphe de connaissances RDF (Turtle), puis exécuter des requêtes SPARQL.

## Objectif
- Ingestion de textes Wikipédia
- Pipeline modulaire : preprocessing → NER → relation extraction → mapping ontologies → génération RDF → requêtes SPARQL
- Sorties : `outputs/graph.ttl`, logs, artefacts de démo

## Installation
Prérequis : Python 3.11+

```bash
poetry config virtualenvs.in-project true
poetry env use python3.11
poetry install
poetry run pre-commit install
```

## Usage
Exemple minimal :

```bash
poetry run tx2g run --input data/raw --output outputs/graph.ttl --mode rules
```

## Structure
```
.
├─ src/tx2g/           # Package principal
├─ src/tx2g/pipeline/  # Étapes du pipeline
├─ tests/              # Tests
├─ data/raw/           # Données d'entrée (TXT)
├─ outputs/            # Sorties (TTL, logs)
└─ docs/               # Documentation
```

## Développement
Commandes utiles :

```bash
make setup
make format
make lint
make test
make run
```

## Notes
- Mode `llm` est un stub (TODO).
- Le pipeline est local-first, sans dépendances cloud.
