# Pull Request Template

## What does this PR do?

## Checklist

- [ ] Lint + format pass (`uv run ruff check . && uv run ruff format --check .`)
- [ ] Types pass (`uv run mypy src`)
- [ ] Registry validation passes (`uv run python scripts/validate_registry.py`)
- [ ] Dataset validation passes (`uv run python scripts/validate_datasets.py`)
- [ ] Tests pass (`uv run pytest`)
- [ ] Vietnamese diacritics are correct
- [ ] No placeholder values (`"unknown"`, `""`, sentinel dates)
- [ ] Provenance metadata included where applicable
