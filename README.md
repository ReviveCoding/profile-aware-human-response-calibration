# Profile-Aware Human Response Calibration

Reliability-first calibration and release certification for probabilistic human-response models under finite samples and profile shift.

This research preview provides a compact, auditable implementation of:

- profile-aware candidate selection;
- finite-sample risk and utility certification;
- simplex-aware direct standardization under estimated target profile masses;
- conservative backend selection;
- sequential evaluation with early stopping;
- explicit no-call decisions when no candidate is certified.

## Key results

- Direct simplex standardization recovered 110/200 and 177/200 approvals at 32,768 and 65,536 labels, compared with 0/200 for a rectangular ratio uncertainty bound.
- A conservative backend selector reached 182/200 approvals in the low-order setting while preserving matched and survey controls.
- Low-budget survey approvals increased from 6/50 to 22/50 at 24,576 labels and from 21/50 to 35/50 at 32,768 labels.
- Sequential certification preserved 42/50 approvals while reducing mean calibration labels by 21.0%.
- The audited study recorded zero observed false approvals across 13,570 synthetic method-level decisions.

## Scope

The reported certification results use synthetic known-support experiments. The original human-response calibration study reported a 34.7% reduction in aggregate total variation and a 0.43% improvement in half-Brier loss on an ANES 2024 development cohort. No new human-response holdout was evaluated for this release.

## Quick start

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

See [the technical report](docs/TECHNICAL_REPORT.md), [release notes](RELEASE_NOTES.md), and [claims and limitations](docs/CLAIMS_AND_LIMITATIONS.md).
