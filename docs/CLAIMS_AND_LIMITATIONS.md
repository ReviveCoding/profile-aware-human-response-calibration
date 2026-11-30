# Claims and Limitations

## Supported claims

- The original ANES 2024 development-cohort calibration reduced aggregate total variation by 34.7% and improved half-Brier loss by 0.43%.
- In synthetic finite-profile shift, simplex-aware direct standardization recovered 110/200 and 177/200 approvals at 32,768 and 65,536 labels, compared with 0/200 under the prior rectangular uncertainty bound.
- A conservative backend selector reached 182/200 low-order approvals while preserving matched and survey controls.
- Low-budget survey approvals increased from 6/50 to 22/50 at 24,576 labels and from 21/50 to 35/50 at 32,768 labels.
- Sequential certification preserved 42/50 approvals while reducing mean calibration labels by 21.0%.
- The audit covered 13,570 synthetic decisions and 6,308,290 numeric elements; 783/783 regression tests passed and zero false approvals were observed.

## Limitations

- Synthetic certification results are not human-subject validation.
- Direct standardization assumes finite profiles and profile-conditional transport.
- Zero observed false approvals does not imply a theoretical error probability of zero.
- Transfer and rare-profile settings remain unresolved and retain a no-call decision.
- Candidate-generation generalization remains the leading bottleneck.
- No new human-response holdout was evaluated for this release.
