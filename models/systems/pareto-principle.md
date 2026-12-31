---
id: pareto-principle
category: systems
---

# Pareto Principle

**Idea:** Look for a small subset of causes responsible for a disproportionately large share of outcomes.

**Use when:** resources are limited and causes have uneven impact.

```mermaid
flowchart TD
A[All causes] --> B[Rank by measured impact]
B --> C[High-impact subset]
C --> D[Focused intervention]
```

## Apply

1. Collect comparable data.
2. Group causes.
3. Rank by impact.
4. Calculate cumulative share.
5. Prioritize the largest addressable contributors.

## Example

Group transaction failures by root cause. If a few categories account for most failures, address those rather than scattered minor errors.

## Watch out

The 80/20 ratio is a heuristic, not a law; do not assume the distribution.

## AI instruction

> Rank causes by measured contribution, show cumulative impact, and identify high-return interventions without assuming an exact 80/20 split. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Joseph M. Juran, Quality Control Handbook (1951).
