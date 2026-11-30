<div align="center">

# Profile-Aware Human Response Calibration

Finite-sample, reliability-first calibration and release certification for probabilistic human-response models under profile shift.

[![CI](https://github.com/ReviveCoding/profile-aware-human-response-calibration/actions/workflows/ci.yml/badge.svg)](https://github.com/ReviveCoding/profile-aware-human-response-calibration/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11%20to%203.13-3776AB)
![Status](https://img.shields.io/badge/status-research%20preview-6F42C1)
![Release](https://img.shields.io/badge/release-v0.1.0--rc1-2EA44F)
![License](https://img.shields.io/badge/license-all%20rights%20reserved-lightgrey)

[Technical report](docs/TECHNICAL_REPORT.md) · [Architecture](docs/ARCHITECTURE.md) · [Reproducibility](docs/REPRODUCIBILITY.md) · [Claims and limitations](docs/CLAIMS_AND_LIMITATIONS.md) · [Latest prerelease](https://github.com/ReviveCoding/profile-aware-human-response-calibration/releases/tag/v0.1.0-rc1)

</div>

## Overview

This repository contains a compact, auditable implementation of a release-decision framework for probabilistic human-response calibration. A correction is released only when it satisfies a complete finite-sample contract covering predictive loss, question-level risk, profile-level risk, Brier loss, and minimum utility. When no candidate satisfies that contract, the system returns a no-call and preserves the baseline model.

The implementation focuses on four capabilities:

1. profile-aware candidate selection using the weakest normalized margin;
2. finite-sample one-sided certification for bounded outcomes;
3. direct standardization under uncertain target profile masses;
4. pre-specified sequential evaluation with early approval or no-call.

## Research preview highlights

| Capability | Result | Scope |
| --- | ---: | --- |
| Estimated target-profile shift | 110/200 and 177/200 approvals at 32,768 and 65,536 labels, versus 0/200 for the prior rectangular ratio bound | Synthetic finite-profile shift |
| Conservative certificate routing | 182/200 approvals in the low-order setting | Synthetic known-support benchmark |
| Low-budget survey calibration | 6/50 to 22/50 at 24,576 labels; 21/50 to 35/50 at 32,768 labels | Synthetic known-weight survey setting |
| Sequential certification | 42/50 approvals preserved with 21.0% fewer mean calibration labels | Synthetic survey setting |
| Audit coverage | 13,570 method-level decisions, 6,308,290 numeric elements, 783/783 regression tests | Audited research program |

Zero observed false approvals is an empirical result from the audited synthetic experiments. It is not a claim that the theoretical error probability is zero.

## System at a glance

```mermaid
flowchart LR
    A[Baseline probability model] --> B[Constraint-preserving candidates]
    B --> C[Independent selection split]
    C --> D[Candidate family and certificate backend]
    D --> E[Final calibration sample]
    E --> F{Complete contract satisfied?}
    F -->|Yes| G[Release certified candidate]
    F -->|No| H[No-call and retain baseline]
    T[Target profile sample] --> I[Simplex-aware mass region]
    I --> E
```

The candidate-fitting, pilot-selection, final-calibration, and population-evaluation roles are kept separate. Population truth is used only after the release decision for evaluation.

## Release contract

A candidate can be approved only when every required condition passes:

- average log-loss improvement;
- no increase in designated question-level risk;
- no increase in profile-task risk when the profile contract is active;
- no increase in half-Brier loss;
- a certified utility lower bound of at least 0.001.

Candidate-internal conditions form an intersection-union contract. Candidate-family multiplicity is controlled before selecting the highest-utility certified candidate.

## Quick start

```bash
git clone https://github.com/ReviveCoding/profile-aware-human-response-calibration.git
cd profile-aware-human-response-calibration
python -m venv .venv
```

Activate the environment, then install and validate the package:

```bash
python -m pip install --upgrade pip
python -m pip install -e .
python scripts/validate_repository.py
python -m unittest discover -s tests -v
```

### Minimal example

```python
from profile_calibration import (
    direct_standardized_interval,
    select_candidates,
    sequential_certify,
)

interval = direct_standardized_interval(
    mass_lower=[0.35, 0.55],
    mass_upper=[0.45, 0.65],
    outcome_lower=[0.10, 0.30],
    outcome_upper=[0.20, 0.40],
)

selected = select_candidates(
    scores=[
        [0.40, 0.12, 0.18],
        [0.24, 0.23, 0.21],
        [0.31, 0.16, 0.27],
    ],
    family_size=2,
)

decision = sequential_certify(
    checkpoints=[8_192, 16_384, 32_768],
    alpha_spending=[0.01, 0.01, 0.01],
    evaluator=lambda labels, alpha: labels >= 16_384,
)

print(interval)
print(selected)
print(decision)
```

A runnable version is available at [`examples/quickstart.py`](examples/quickstart.py).

## Public API

| Function | Purpose |
| --- | --- |
| `empirical_bernstein_lower` | One-sided lower bound for a bounded mean |
| `empirical_bernstein_upper` | One-sided upper bound for a bounded mean |
| `direct_standardized_interval` | Target-mean interval over a box-simplex mass region |
| `select_candidates` | Rank candidates by the weakest profile-aware margin |
| `sequential_certify` | Apply pre-specified checkpoints and alpha spending |

## Repository map

```text
src/profile_calibration/   Core statistical and decision procedures
examples/                  Minimal executable examples
tests/                     Unit and contract tests
docs/                      Technical, architecture, and reproducibility notes
results/                   Compact audited metrics and release summary
scripts/                   Repository validation and release-asset builders
.github/workflows/         CI and tag-triggered prerelease automation
```

## Evidence boundaries

The certification results in this repository are synthetic known-support experiments unless explicitly identified otherwise. The original human-response calibration study reported a 34.7% reduction in aggregate total variation and a 0.43% improvement in half-Brier loss on an ANES 2024 development cohort. No new human-response holdout was evaluated for this research preview.

Direct standardization assumes finite profiles and profile-conditional transport. Profile transfer, rare-profile candidate generation, and fully independent candidate-refitting generalization remain open research areas. See [`docs/CLAIMS_AND_LIMITATIONS.md`](docs/CLAIMS_AND_LIMITATIONS.md) for approved and restricted interpretations.

## Reproducibility and release verification

```bash
python scripts/validate_repository.py
python -m unittest discover -s tests -v
python scripts/build_release_assets.py
```

The tagged prerelease includes compact metrics, a result summary, the technical report, and SHA-256 digests. Detailed instructions are in [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md).

## Documentation

- [`docs/TECHNICAL_REPORT.md`](docs/TECHNICAL_REPORT.md): definitions, methods, experiments, results, and current status
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): components, data boundaries, and decision flow
- [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md): environment setup, validation, and release verification
- [`docs/CLAIMS_AND_LIMITATIONS.md`](docs/CLAIMS_AND_LIMITATIONS.md): supported claims and evidence boundaries
- [`RELEASE_NOTES.md`](RELEASE_NOTES.md): prerelease scope and changes
- [`CHANGELOG.md`](CHANGELOG.md): repository history

## Contributing and security

This is a private research preview. Contribution requirements are documented in [`CONTRIBUTING.md`](CONTRIBUTING.md). Security or integrity concerns should follow [`SECURITY.md`](SECURITY.md).

## Citation

Citation metadata is provided in [`CITATION.cff`](CITATION.cff). GitHub can export the recommended citation directly from the repository page.

## License

Copyright © 2026 Jinwoo Bae. All rights reserved. Evaluation access does not grant redistribution, sublicensing, publication, or commercial-use rights. See [`LICENSE.md`](LICENSE.md).