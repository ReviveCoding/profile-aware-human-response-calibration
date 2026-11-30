# Security and Research Integrity

## Supported version

Security and integrity fixes are applied to the current `main` branch and the latest research-preview tag.

## Reporting an issue

Because this is a private repository, report security, data-governance, or research-integrity concerns through a private repository issue and mark the title with `security` or `integrity`. Do not include credentials, protected data, or exploit details in the issue title.

Useful reports include:

- exposed secrets or private data;
- unsafe file handling or dependency behavior;
- a release decision that bypasses the complete contract;
- data leakage between fitting, selection, calibration, and evaluation roles;
- a mismatch between published claims and stored evidence;
- a reproducibility or checksum failure.

## Response principles

Reported issues are evaluated against the frozen release contract and stored artifacts. Affected claims or releases may be withdrawn, corrected, or replaced. No-call behavior is preferred to an unsupported release decision.

## Non-production status

This repository is a research preview, not a production safety system or clinical, legal, financial, or public-policy decision tool.