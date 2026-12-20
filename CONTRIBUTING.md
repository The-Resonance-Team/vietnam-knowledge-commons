# Contributing to VNKC

Thanks for helping build open knowledge infrastructure for Viet Nam. This file is the on-ramp; the rules that keep the data trustworthy live in [DATA_POLICY.md](./DATA_POLICY.md) and [DATA_LICENSES.md](./DATA_LICENSES.md).

## Development setup

Requirements: Python ≥ 3.11 (3.13 is pinned in `.python-version`), [uv](https://docs.astral.sh/uv/). No Node toolchain is needed.

```bash
uv sync --extra dev
uv run ruff check . && uv run ruff format --check .   # lint + format
uv run mypy src                                      # types
uv run pytest                                        # tests
uv run python scripts/validate_registry.py            # registry YAML against schemas/
uv run python scripts/validate_datasets.py            # released datasets against schemas/
```

There are no commit hooks beyond the git-lfs ones in `.husky/_`; run the gate above before pushing.

## Project conventions

- **Modules are deep.** The SDK lives in `src/vnknowledge/`: import only through a module's public entry points, keep helpers private, and treat `schemas/` as the boundary contract (ADR-0002).
- **JSON Schemas in `/schemas` are canonical** (ADR-0002). Change the schema, and both SDKs follow it — never fork the model per language.
- **Vietnamese titles stay in Vietnamese.** English is additional metadata (`name_en`, `title_en`), never a replacement.
- **Tests go through the public interface** of each package (see existing `tests/` folders).

## Data contributions (the important part)

Every source or record contribution **must** include:

1. `provenance` — source URL, retrieval timestamp, method, license status, confidence.
2. A registry entry in `registry/sources.yaml` for new sources, with `robots_txt.reviewed: true` (actually fetch the robots.txt) and a honest `license_status` — `reference-only` when in doubt.
3. No personal data. No filled forms. No fabricated licenses, APIs, URLs, document numbers, or legal statuses.

PRs adding sources or records are rejected if `uv run python scripts/validate_registry.py` or `uv run python scripts/validate_datasets.py` fails.

## Workflow

1. Open or pick an issue — labels follow `docs/agents/triage-labels.md` (`ready-for-agent` and `ready-for-human` are the grab-ables).
2. Branch, commit, push, PR. CI runs lint, format check, mypy, pytest, plus registry/dataset validation.
3. Architectural changes need an ADR in `docs/decisions/` (copy an existing ADR's shape).
4. Legal/licensing uncertainty is not a blocker to discuss — mark it `unknown`/`reference-only` and link it in the PR; see [DATA_LICENSES.md](./DATA_LICENSES.md).

## Code of conduct

[CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) applies to all project spaces.
