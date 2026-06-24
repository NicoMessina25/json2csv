"""Tests for the core JSON-to-CSV conversion service."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest
from hypothesis import given
from hypothesis import strategies as st
from hypothesis.strategies import DrawFn

from json2csv.core import JsonToCsvConverter
from json2csv.exceptions import ConversionRuntimeError
from json2csv.models import ConversionOptions, ConversionRequest


@st.composite
def json_array_rows(draw: DrawFn) -> tuple[list[str], list[dict[str, str]]]:
    """Generate JSON arrays of objects with shared keys."""
    keys = draw(
        st.lists(
            st.text(min_size=1, max_size=5),
            min_size=1,
            max_size=4,
            unique=True,
        )
    )
    value_strategy = st.text(min_size=0, max_size=8)
    rows = draw(
        st.lists(
            st.fixed_dictionaries({key: value_strategy for key in keys}),
            min_size=1,
            max_size=5,
        )
    )
    return keys, rows


def test_convert_text_returns_csv_text() -> None:
    """It converts a JSON array into CSV text."""
    converter = JsonToCsvConverter()

    payload = json.dumps(
        [
            {"id": 1, "name": "A"},
            {"id": 2, "name": "B"},
        ]
    )

    result = converter.convert_text(payload)

    assert result.splitlines() == ["id,name", "1,A", "2,B"]


def test_convert_text_returns_empty_string_for_empty_array() -> None:
    """It returns an empty string for an empty JSON array."""
    converter = JsonToCsvConverter()

    assert converter.convert_text("[]") == ""


def test_convert_text_rejects_invalid_json() -> None:
    """It raises a conversion error for invalid JSON."""
    converter = JsonToCsvConverter()

    with pytest.raises(ConversionRuntimeError):
        converter.convert_text("{not valid json}")


def test_convert_text_rejects_non_array_root() -> None:
    """It raises a conversion error when the JSON root is not an array."""
    converter = JsonToCsvConverter()

    with pytest.raises(ConversionRuntimeError):
        converter.convert_text(json.dumps({"id": 1, "name": "A"}))


def test_convert_text_rejects_array_with_non_objects() -> None:
    """It raises a conversion error when the JSON array contains non-object values."""
    converter = JsonToCsvConverter()

    with pytest.raises(ConversionRuntimeError):
        converter.convert_text(json.dumps([{"id": 1}, "invalid"]))


def test_convert_text_supports_custom_delimiter() -> None:
    """It writes CSV output using the requested delimiter."""
    converter = JsonToCsvConverter()
    options = ConversionOptions(delimiter=";")

    result = converter.convert_text(
        json.dumps(
            [
                {"id": 1, "name": "A"},
                {"id": 2, "name": "B"},
            ]
        ),
        options,
    )

    assert result.splitlines() == ["id;name", "1;A", "2;B"]


def test_convert_file_writes_csv_output(tmp_path: Path) -> None:
    """It writes converted CSV content to a destination file."""
    source = tmp_path / "input.json"
    destination = tmp_path / "nested" / "output.csv"
    source.write_text(
        json.dumps(
            [
                {"id": 1, "name": "A"},
                {"id": 2, "name": "B"},
            ]
        ),
        encoding="utf-8",
    )
    converter = JsonToCsvConverter()

    result = converter.convert_file(
        ConversionRequest(
            source=source,
            destination=destination,
            options=ConversionOptions(),
        )
    )

    assert result == destination
    assert destination.read_text(encoding="utf-8").splitlines() == [
        "id,name",
        "1,A",
        "2,B",
    ]


def test_convert_file_raises_when_source_is_missing(tmp_path: Path) -> None:
    """It raises a domain exception when the source file cannot be read."""
    converter = JsonToCsvConverter()

    with pytest.raises(ConversionRuntimeError):
        converter.convert_file(
            ConversionRequest(
                source=tmp_path / "missing.json",
                destination=tmp_path / "output.csv",
                options=ConversionOptions(),
            )
        )


@given(json_array_rows())
def test_convert_text_preserves_rows(
    data: tuple[list[str], list[dict[str, str]]],
) -> None:
    """It preserves object field values and header order from the first row."""
    keys, rows = data
    converter = JsonToCsvConverter()
    payload = json.dumps(rows)

    result = converter.convert_text(payload)

    expected_buffer = io.StringIO()
    writer = csv.DictWriter(expected_buffer, fieldnames=keys, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

    assert result.replace("\r\n", "\n") == expected_buffer.getvalue().replace(
        "\r\n", "\n"
    )
