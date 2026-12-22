"""Fuzzing harness for CSAF validation and CLI argument parsing."""

from __future__ import annotations

import json
import sys

from csaf_check.cli import build_parser
from csaf_check.validator import ValidationResult, validate


def fuzz_one_input(data: bytes) -> None:
    """Exercise argument parsing and validation wrappers with arbitrary bytes."""
    text = data.decode("utf-8", errors="replace")
    parser = build_parser()
    try:
        parser.parse_args(text.split()[:4])
    except SystemExit:
        pass

    try:
        parsed = json.loads(text)
    except (ValueError, TypeError, RecursionError):
        return

    if isinstance(parsed, dict):
        result = validate(parsed)
        _ = result.to_dict()
        _ = ValidationResult(
            available=result.available,
            is_valid=result.is_valid,
            errors=result.errors,
            note=result.note,
        ).conclusive


def main() -> None:  # pragma: no cover
    import atheris

    atheris.Setup(sys.argv, fuzz_one_input)
    atheris.Fuzz()


if __name__ == "__main__":  # pragma: no cover
    main()
