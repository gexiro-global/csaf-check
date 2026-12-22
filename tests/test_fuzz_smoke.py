"""Deterministic smoke tests for the CSAF input fuzz harness."""

from __future__ import annotations

import importlib.util
import pathlib
import random

from csaf_check import validator as validator_module

FUZZ_PATH = pathlib.Path(__file__).resolve().parent.parent / "fuzz" / "fuzz_csaf_inputs.py"
SPEC = importlib.util.spec_from_file_location("fuzz_csaf_inputs", FUZZ_PATH)
assert SPEC is not None and SPEC.loader is not None
fuzz_mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fuzz_mod)


def test_fuzz_csaf_inputs_corner_cases(monkeypatch):
    monkeypatch.setattr(validator_module, "_JS", "/nonexistent/csaf_validate.cjs")
    corpus = [
        b"",
        b"\x00\xff",
        b"--json -",
        b"{}",
        b'{"document": {"csaf_version": "2.0"}}',
    ]
    for sample in corpus:
        fuzz_mod.fuzz_one_input(sample)


def test_fuzz_csaf_inputs_seeded_corpus(monkeypatch):
    monkeypatch.setattr(validator_module, "_JS", "/nonexistent/csaf_validate.cjs")
    rng = random.Random(20261222)
    for _ in range(200):
        size = rng.randint(0, 256)
        payload = bytes(rng.randrange(256) for _ in range(size))
        fuzz_mod.fuzz_one_input(payload)
