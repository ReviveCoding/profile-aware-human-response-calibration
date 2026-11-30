# Architecture

## Purpose

The repository implements a compact release-decision layer for probabilistic calibration. It does not train a general-purpose prediction model. It evaluates a finite family of correction candidates and releases one only when the complete statistical contract is satisfied.

## Decision flow

```mermaid
flowchart TD
    A[Baseline joint probability model] --> B[Constraint-preserving candidate generator]
    B --> C[Candidate-fitting data]
    C --> D[Independent selection split]
    D --> E[Candidate family selection]
    D --> F[Certificate backend selection]
    E --> G[Final calibration data]
    F --> G
    H[Unlabeled target-profile sample] --> I[Target-mass confidence region]
    I --> G
    G --> J[Finite-sample contract]
    J --> K{All conditions pass?}
    K -->|Yes| L[Release highest-utility certified candidate]
    K -->|No| M[No-call and preserve baseline]
    N[Population truth] --> O[Post-decision evaluation only]
    L --> O
    M --> O
```

## Components

### Bounded-mean confidence bounds

`src/profile_calibration/bounds.py` implements one-sided empirical-Bernstein bounds for bounded observations. The caller declares the support and error level. Values outside the declared support are rejected.

### Simplex-aware direct standardization

`src/profile_calibration/direct_standardization.py` bounds a target mean when target profile masses and profile-conditional outcomes are uncertain. The mass region is the intersection of coordinate-wise bounds and the probability simplex. The target interval is optimized over the feasible vertices of that region.

This structure avoids treating mutually incompatible extreme profile masses as if they could occur simultaneously.

### Profile-aware candidate selection

`src/profile_calibration/selection.py` ranks each candidate by its weakest normalized certification margin. The average margin is used as a deterministic tie-breaker. A small family is retained so the final error budget is not spread across unnecessary candidates.

### Sequential certification

`src/profile_calibration/sequential.py` evaluates a fixed sequence of checkpoints. Checkpoints and alpha spending are specified before outcomes are observed. Approval occurs at the first checkpoint where the supplied complete-contract evaluator returns true. If none passes, the result is a no-call at the final checkpoint.

## Data-role separation

The research design separates four roles:

| Role | Permitted use |
| --- | --- |
| Candidate fitting | Construct constraint-preserving corrections |
| Selection split | Rank candidates, fix signs, and select the certificate backend |
| Final calibration | Compute release bounds and the approve-or-no-call decision |
| Population evaluation | Measure true validity and utility after the decision |

Population evaluation must not influence candidate ranking, backend routing, error-budget allocation, or stopping decisions.

## Complete release contract

A candidate is eligible only when every active requirement passes:

1. average log-loss improvement;
2. no increase in designated question-level risk;
3. no increase in active profile-task risk;
4. no increase in half-Brier loss;
5. certified profile utility of at least 0.001.

These conditions form an intersection-union test inside each candidate. Candidate-family multiplicity is controlled separately.

## Shift handling

For finite-profile target shift, the target estimand can be written as a weighted sum of profile-conditional outcomes. The direct-standardization component combines:

- a simultaneous confidence region for target profile masses;
- profile-conditional outcome intervals from the calibration sample;
- simplex constraints that require nonnegative masses summing to one.

The current research preview assumes profile-conditional transport. Conditional outcome shift within a profile is outside the present guarantee.

## Failure semantics

No-call is a first-class release outcome. It means that available evidence was insufficient to certify a candidate under the pre-specified contract. It does not mean that every candidate is harmful, and it is not converted into an approval by changing thresholds after evaluation.

## Compact implementation boundary

The repository contains the core statistical mechanisms and compact audited summaries. The full research program also includes larger synthetic law libraries, candidate-generation experiments, exact audits, negative results, and full reproducibility bundles that are maintained outside Git history because of size and data-governance constraints.