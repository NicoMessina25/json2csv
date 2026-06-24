"""Tests for the command line interface."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from json2csv.cli import main


def test_main_generates_csv_file(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The CLI converts a JSON source file into a CSV destination file."""
    source = tmp_path / "input.json"
    destination = tmp_path / "output.csv"
    source.write_text(
        json.dumps(
            [
                {"name": "Ada", "role": "Engineer"},
                {"name": "Grace", "role": "Scientist"},
            ]
        ),
        encoding="utf-8",
    )

    result = main([str(source), "--output", str(destination)])

    assert result == 0
    assert destination.read_text(encoding="utf-8").splitlines() == [
        "name,role",
        "Ada,Engineer",
        "Grace,Scientist",
    ]
    assert "Generated" in capsys.readouterr().out


def test_main_returns_error_for_missing_source(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The CLI exits with a non-zero code for missing input files."""
    source = tmp_path / "missing.csv"
    destination = tmp_path / "output.json"

    result = main([str(source), "--output", str(destination)])

    assert result == 1
    assert "error" in capsys.readouterr().err.lower()
