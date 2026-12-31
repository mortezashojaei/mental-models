---
id: counterfactual-reasoning
category: reasoning
---

# Counterfactual Reasoning

**Idea:** Estimate what would have happened without an intervention.

**Use when:** A before-and-after comparison looks convincing.

```mermaid
flowchart TD
A["Observed gain 8 points"] --> C["Estimated lift 2 points"]
B["Comparison gain 6 points"] --> C["Estimated lift 2 points"]
```

## Apply

1. Define the outcome and time window.
2. Find an unaffected comparison with a similar prior trend.
3. Check concurrent changes and spillovers.

## Example

After a new onboarding flow, activation rises 8 percentage points. Comparable untreated teams gain 6 points. The estimated lift is 2 points if their trends would have stayed parallel.

## Watch out

Self-selection or a simultaneous campaign can invalidate the comparison.

## AI instruction

> Estimate the untreated outcome and name the assumption that makes the comparison credible. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Hernán and Robins, Causal Inference: What If (2020).
