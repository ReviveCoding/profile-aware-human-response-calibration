# Changelog

All notable repository changes are recorded here.

## Unreleased

### Added

- expanded project overview with architecture, API, evidence scope, and reproducibility guidance;
- architecture and reproducibility documents;
- runnable quick-start example;
- contribution and security policies;
- multi-version CI, package-build validation, and dependency-update configuration;
- structured issue and pull-request templates.

### Changed

- Bounded finite floating-point tolerance cases in direct standardization. If the exact interval cannot be resolved within the boundary-work budget, the function raises `NumericalBoundaryError` (a `ValueError`); callers should withhold the decision for that interval.

- enriched Python package metadata and project links;
- exported public result and decision dataclasses from the package root;
- strengthened repository validation and documentation checks.

## v0.1.0-rc1 - 2026-11-30

### Added

- compact implementations of bounded one-sided confidence bounds;
- simplex-aware direct standardization;
- weakest-margin candidate selection;
- pre-specified sequential certification;
- audited result summaries and research-preview documentation;
- CI and tag-triggered prerelease automation.

### Evidence boundaries

- certification results are synthetic unless explicitly identified as the ANES 2024 development-cohort result;
- no new human-response holdout was evaluated;
- profile transfer and rare-profile candidate generation remain unresolved.