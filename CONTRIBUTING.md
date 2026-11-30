# Contributing

This repository is a private research preview. Contributions should preserve the statistical contract, evidence boundaries, and auditability of every release decision.

## Development workflow

1. Create a focused branch from `main`.
2. Keep changes narrow enough to attribute performance or validity changes to one mechanism.
3. Add or update tests for every public behavior change.
4. Run repository validation, unit tests, the quick-start example, and package build locally.
5. Open a pull request describing the method change, evidence scope, and any new limitations.

## Required checks

```bash
python -m pip install -e .
python scripts/validate_repository.py
python -m unittest discover -s tests -v
python examples/quickstart.py
python -m pip install build
python -m build
```

## Statistical-change requirements

A pull request that changes a bound, selection rule, stopping rule, or release threshold must document:

- the estimand and release contract;
- the independent data role used for each adaptive choice;
- the candidate-family error-control rule;
- null and non-regression checks;
- the exact claim that the evidence supports;
- negative or inconclusive results discovered during development.

Thresholds and evaluation contracts must not be changed after inspecting final-calibration or holdout outcomes.

## Data and privacy

Do not commit protected human-response data, private survey extracts, credentials, access tokens, or machine-specific paths. Use compact synthetic fixtures for tests. Large or restricted artifacts belong in controlled release storage, not Git history.

## Documentation style

Use external, descriptive terminology. Avoid internal run labels when a method name or plain-language description is available. Keep actual human-data results separate from synthetic certification results.

## Licensing

Contributions do not change the repository license. Redistribution and external publication require prior written permission from the repository owner.