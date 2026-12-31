---
id: signal-detection-theory
category: decision-making
---

# Signal Detection Theory

**Idea:** A decision threshold trades missed events against false alarms.

**Use when:** A classifier or alert system creates costly errors.

```mermaid
flowchart TD
A["Lower threshold"] --> B["Fewer misses"]
A["Lower threshold"] --> C["More false alarms"]
```

## Apply

1. Define positives and negatives.
2. Measure misses and false alarms across thresholds.
3. Weight errors by frequency and cost.

## Example

With a miss costing 20 and a false alert costing 1, avoiding two misses at the price of 15 extra alerts saves 25 cost units.

## Watch out

A threshold tuned on last month’s mix may fail after prevalence changes.

## AI instruction

> Compare confusion matrices at two thresholds using explicit error costs. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Green and Swets, Signal Detection Theory and Psychophysics (1966).
