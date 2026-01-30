"""Basic smoke tests."""

from __future__ import annotations

from pathlib import Path

from tx2g.pipeline import run_pipeline


def test_project_structure() -> None:
    """Ensure core folders exist."""

    assert Path("src/tx2g").exists()
    assert Path("data/raw").exists()
    assert Path("outputs").exists()


def test_pipeline_mock(tmp_path: Path) -> None:
    """Run pipeline on a tiny mock input."""

    input_dir = tmp_path / "raw"
    input_dir.mkdir()
    (input_dir / "doc.txt").write_text("Paris is the capital of France.")

    output_path = tmp_path / "graph.ttl"
    artifact = run_pipeline(input_dir=input_dir, output_path=output_path, mode="rules")

    assert output_path.exists()
    assert artifact["path"] == str(output_path)
