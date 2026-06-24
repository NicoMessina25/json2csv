"""Core conversion services."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path
from typing import Any, Final, cast

from json2csv.exceptions import (
    ConversionRuntimeError,
    InputValidationError,
)
from json2csv.models import (
    ConversionOptions,
    ConversionRequest,
)

DEFAULT_NEWLINE: Final[str] = ""


class JsonToCsvConverter:
    """Convert JSON content into CSV representations."""

    def convert_text(
        self,
        json_text: str,
        options: ConversionOptions | None = None,
    ) -> str:
        """Convert JSON text content into a CSV string."""
        selected_options = options or ConversionOptions()
        self._validate_options(selected_options)

        try:
            data = json.loads(json_text)
        except json.JSONDecodeError as error:
            msg = "Unable to parse JSON text."
            raise ConversionRuntimeError(msg) from error

        rows = self._validate_json_structure(data)

        output = io.StringIO()

        if rows:
            writer = csv.DictWriter(
                output,
                fieldnames=list(rows[0].keys()),
                delimiter=selected_options.delimiter,
            )
            writer.writeheader()
            writer.writerows(rows)

        return output.getvalue()

    def convert_file(self, request: ConversionRequest) -> Path:
        """Convert a JSON file into a CSV file and return the destination path."""
        self._validate_options(request.options)

        try:
            with request.source.open(
                "r",
                encoding=request.options.input_encoding,
            ) as source_file:
                data = json.load(source_file)

        except FileNotFoundError as error:
            msg = f"Source file not found: {request.source}"
            raise ConversionRuntimeError(msg) from error

        except OSError as error:
            msg = f"Unable to read source file: {request.source}"
            raise ConversionRuntimeError(msg) from error

        except json.JSONDecodeError as error:
            msg = f"Unable to parse source JSON file: {request.source}"
            raise ConversionRuntimeError(msg) from error

        rows = self._validate_json_structure(data)

        try:
            request.destination.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            with request.destination.open(
                "w",
                encoding=request.options.output_encoding,
                newline=DEFAULT_NEWLINE,
            ) as destination_file:

                if rows:
                    writer = csv.DictWriter(
                        destination_file,
                        fieldnames=list(rows[0].keys()),
                        delimiter=request.options.delimiter,
                    )
                    writer.writeheader()
                    writer.writerows(rows)

        except OSError as error:
            msg = f"Unable to write destination file: {request.destination}"
            raise ConversionRuntimeError(msg) from error

        return request.destination

    def _validate_json_structure(
        self,
        data: object,
    ) -> list[dict[str, Any]]:
        """Validate that JSON data is a list of objects."""
        if not isinstance(data, list):
            msg = "JSON root element must be an array."
            raise ConversionRuntimeError(msg)

        rows = cast(list[object], data)
        validated_rows: list[dict[str, Any]] = []
        for item in rows:
            if not isinstance(item, dict):
                msg = "JSON array must contain only objects."
                raise ConversionRuntimeError(msg)

            validated_rows.append(cast(dict[str, Any], item))

        return validated_rows

    def _validate_options(
        self,
        options: ConversionOptions,
    ) -> None:
        """Validate user-selected options and map errors to domain exceptions."""
        try:
            options.validate()
        except ValueError as error:
            raise InputValidationError(str(error)) from error
