# csaf-check

[![CI](https://github.com/gexiro-global/csaf-check/actions/workflows/ci.yml/badge.svg)](https://github.com/gexiro-global/csaf-check/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/csaf-check.svg)](https://pypi.org/project/csaf-check/)
[![Python](https://img.shields.io/pypi/pyversions/csaf-check.svg)](https://pypi.org/project/csaf-check/)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/gexiro-global/csaf-check/badge)](https://scorecard.dev/viewer/?uri=github.com/gexiro-global/csaf-check)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18532/badge)](https://www.bestpractices.dev/projects/18532)
[Security and trust evidence](docs/SECURITY-TRUST.md) documents the project's policies and automated checks. Self-reported [OpenSSF Best Practices (Passing)](https://www.bestpractices.dev/projects/18532) status is not a certification or proof that software is vulnerability-free.

Validate CSAF 2.0 advisories from Python, using the same validator Secvisogram runs, and get an
honest answer when that validator is not installed.

## The problem

If you publish security advisories as CSAF, you want schema validation in your release pipeline,
not in a browser tab at the end. The authoritative implementation of the CSAF 2.0 mandatory tests
is [`@secvisogram/csaf-validator-lib`](https://github.com/secvisogram/csaf-validator-lib), which is
JavaScript. Reimplementing the schema in Python means maintaining a second, subtly different
opinion about what "valid" means; yours will be the wrong one.

So this package does not reimplement anything. It bridges to the real validator and handles the
part that is annoying to get right: **what happens when the validator is not there.**

## The contract

`validate()` never raises. Not when Node is missing, not when the library is absent, not when the
validator times out or returns something unexpected. Each of those returns a result that says so:

```python
from csaf_check import validate

result = validate(advisory_dict)

result.available   # could the validator run at all?
result.is_valid    # True / False / None when no verdict was reached
result.errors      # one message per failed mandatory test
result.note        # why there is no verdict, when there isn't
result.conclusive  # available and a verdict exists
```

This matters because the alternative (a validator that throws on a missing optional dependency)
turns a quality gate into a hard dependency, and every caller ends up wrapping it in `try/except`
and swallowing real failures along with the boring ones.

## Install

```bash
pip install csaf-check
```

That gives you the Python API and CLI. For actual validation you also need Node.js (`>= 22.19`,
LTS Node 24 recommended for `@secvisogram/csaf-validator-lib` 4.x) and the validator library:

```bash
npm install @secvisogram/csaf-validator-lib
```

The **default is intentionally lenient**: without the JavaScript validator, `csaf-check` prints
`UNKNOWN - validator unavailable` and exits `0`, so CI environments without Node or the validator
do not break. Strict handling is an explicit opt-in: add `--require-validator` to make validator
unavailability exit `3`.

The validator is found either next to the installed package or under `node_modules` in your current
working directory, so running `npm install` in your own project directory is enough; you do not
have to install it into `site-packages`. `NODE_PATH` is honoured as well.

**Trust boundary:** `csaf-check` executes `node` from `PATH` and loads the validator through
`NODE_PATH` or local `node_modules`. Run it only with a trusted `PATH` and a clean Node
environment; see [SECURITY.md](SECURITY.md) for the threat model.

## CLI

```bash
csaf-check examples/advisory-minimal.json                      # human-readable verdict
csaf-check examples/advisory-minimal.json --json               # machine-readable
csaf-check - < examples/advisory-minimal.json                  # stdin
csaf-check examples/advisory-minimal.json --require-validator  # fail if no verdict is possible
```

Exit codes: `0` valid (or inconclusive without `--require-validator`); `1` invalid;
`2` unreadable or malformed input; `3` no verdict possible and `--require-validator` was set.

## Python API

```python
import json
from csaf_check import validate, validator_available

if not validator_available():
    print("install Node.js to enable strict validation")

with open("advisory.json", encoding="utf-8") as fh:
    result = validate(json.load(fh))

if result.conclusive and not result.is_valid:
    for message in result.errors:
        print("FAIL", message)
```

## What this does NOT do

- It does not generate CSAF documents. It only validates ones you already have.
- It runs the mandatory tests only, not the informative or optional profiles.
- It does not check that your advisory is *correct*, only that it is well-formed. A schema-valid
  document can still describe the wrong product or the wrong affected range.
- It does not publish anything, sign anything, or talk to any network service.
- It is not legal advice about the EU Cyber Resilience Act. CRA is format-neutral and does not
  mandate CSAF. CSAF is a good machine-readable choice for advisories and VEX, not a compliance
  checkbox.

## Examples

`examples/advisory-minimal.json` is a small synthetic advisory for a fictional vendor using a
placeholder CVE identifier. `examples/advisory-invalid.json` is deliberately missing the mandatory
`tracking` object. Both exist to exercise this wrapper; neither describes a real product or a real
vulnerability.

## Testing

```bash
pip install -e ".[dev]"
pytest -q
```

The suite runs without Node.js on purpose; the degradation path is the part most likely to rot.

## License

Apache-2.0. See [LICENSE](LICENSE).

Built and maintained by [Gexiro Global Enterprises Ltd](https://gexiro.com).

Third-party attribution: see [NOTICE](NOTICE).

Part of the [Gexiro open-source toolkit](https://github.com/gexiro-global).
