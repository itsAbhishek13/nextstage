# Phase 8: Responsible AI Evaluation

Phase 8 evaluates AI-assisted diagnoses using human review records from Phase 7.

## Metrics

- Acceptance rate
- Edit rate
- Rejection rate
- Human agreement rate
- Average AI confidence
- Confidence buckets and agreement by confidence level
- High-confidence errors

## Important interpretation

An ACCEPT decision is treated as human agreement with the AI recommendation.
An EDIT or REJECT decision is treated as human correction or disagreement.

These metrics are not automatically equivalent to objective diagnostic accuracy
unless an independently validated ground truth is available to the evaluation
process. This distinction is intentional because NetSage keeps `expected_fault`
and `fix_steps` out of the AI input.

## High-confidence errors

A high-confidence error is defined as an AI diagnosis whose confidence is at or
above the configured threshold, while a human reviewer EDITS or REJECTS it.

Each logged error records:

- AI diagnosis
- AI confidence
- Human decision
- Human final diagnosis where supplied
- Correction reason
- Guidance for reviewing the available evidence and improving calibration

## Core principle

High confidence does not make an unsupported diagnosis trustworthy.
Human oversight remains part of the final decision process.
