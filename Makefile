.PHONY: setup format lint test run clean

setup:
	poetry config virtualenvs.in-project true
	poetry env use python3.11
	poetry install
	poetry run pre-commit install

format:
	poetry run ruff format

lint:
	poetry run ruff check .

test:
	poetry run pytest

run:
	poetry run tx2g --input data/raw --output outputs/graph.ttl --mode rules

clean:
	rm -rf .pytest_cache .ruff_cache dist build
