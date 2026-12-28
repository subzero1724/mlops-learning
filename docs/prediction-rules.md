# Prediction Business Rules

## Objective

Identify shipments that have a high risk
of delivery delays.

## Input

The prediction system receives a risk score
between 0.0 and 1.0.

## Decision Threshold

The decision threshold is 0.70.

## Business Rules

- Score >= 0.70 requires inspection.
- Score < 0.70 does not require inspection.
- Score < 0.0 must be rejected.
- Score > 1.0 must be rejected.

## Expected Behavior

| Risk Score | Expected Result |
|------------|-----------------|
| -0.01      | Invalid         |
| 0.00       | False           |
| 0.50       | False           |
| 0.69       | False           |
| 0.70       | True            |
| 0.71       | True            |
| 1.00       | True            |
| 1.01       | Invalid         |