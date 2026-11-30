# Technical Report

## Definition and motivation

Profile-aware human-response calibration adjusts a baseline joint probability model while preserving protected marginals and certifying that each released correction improves a pre-specified utility without increasing average, question-level, or profile-level risk. The system returns a no-call when no candidate satisfies the complete contract.

## Objectives

1. Generate constraint-preserving calibration candidates.
2. Keep candidate fitting, pilot selection, final calibration, and population evaluation separate.
3. Certify log-loss, Brier, question-level risk, profile-level risk, and a minimum utility gain.
4. Handle target profile shift with finite-sample uncertainty.
5. Reduce evaluation cost through pre-specified sequential checkpoints.

## System structure

The pipeline contains five stages: baseline joint model, constraint-preserving candidate generator, independent candidate and backend selector, finite-sample certification engine, and approve-or-no-call release policy. Candidate-internal conditions use an intersection-union contract; candidate-family multiplicity is controlled before selecting the highest-utility certified candidate.

## Core methods

### Profile-aware utility

The profile-weighted objective sums calibration-error reduction after taking absolute values within each profile. This prevents improvements in one profile from cancelling deterioration in another.

### Direct standardization under shift

Target profile masses are estimated jointly inside a box-simplex confidence region. Profile-conditional outcome intervals are then combined directly over this region. This avoids the excessive conservatism of independent ratio bounds that allow incompatible extreme profile weights simultaneously.

### Candidate selection

An independent selection split ranks candidates by their weakest normalized margin across average log loss, profile-task risk, Brier loss, and profile utility. A small candidate family receives the final error budget.

### Backend selection

A conservative lower-confidence rule selects a joint utility certificate only when its estimated advantage is stable; otherwise the procedure falls back to the hierarchical certificate.

### Sequential certification

Fixed checkpoints and alpha spending are specified before observing calibration outcomes. A candidate can be approved early only after satisfying the complete contract at a checkpoint; otherwise evaluation continues or ends in a no-call.

## Data and experiments

The certification study uses synthetic known-support laws designed to isolate matched signal, profile heterogeneity, target profile shift, low-order bias, transfer, rare-profile shift, and null conditions. The human-response calibration study used an ANES 2024 development cohort, but no new human-response holdout was evaluated in this release.

## Evaluation metrics

- approval rate and no-call rate;
- average and approval-conditional profile utility;
- log-loss and half-Brier differences;
- question-level and profile-task harm counts;
- candidate availability and candidate-family recall;
- confidence-interval width;
- labels used per approved decision;
- observed false approvals;
- deterministic replay, regression, and manifest checks.

## Main results

- The original ANES development-cohort calibration reduced aggregate total variation by 34.7% and improved half-Brier loss by 0.43%.
- Simplex-aware direct standardization recovered 110/200 and 177/200 approvals at 32,768 and 65,536 labels, compared with 0/200 under the prior rectangular uncertainty bound.
- The conservative backend selector reached 182/200 approvals in the low-order setting while retaining matched and survey controls.
- At 24,576 labels, repaired single-candidate selection improved survey approvals from 6/50 to 22/50. At 32,768 labels, approvals improved from 21/50 to 35/50.
- Sequential certification retained 42/50 approvals while reducing mean labels from 65,536 to 51,773, a 21.0% reduction.
- The audit covered 13,570 method-level decisions and 6,308,290 numeric elements; 783/783 regression tests passed and zero false approvals were observed.

## Negative and unresolved results

Simple convex paths did not solve profile transfer. Rare-profile candidate generation produced utility headroom but failed the strict profile-risk contract. Fresh candidate refitting reduced heterogeneous performance, identifying candidate-generation generalization as the leading remaining bottleneck.

## Current status and future work

The finite-profile synthetic certification components are mature enough for a research preview. The remaining work is to validate candidate fitting across fully independent pipelines, stress the profile-conditional transport assumption, improve safe candidate generation for transfer and rare profiles, and execute a single pre-registered human-response holdout after those gates pass.

## Evidence boundaries

The synthetic approval counts are not human-subject results. Zero observed false approvals is not a claim of zero theoretical error probability. Reported comparisons are procedure-specific and do not establish universal dominance across all possible shifts or candidate generators.
