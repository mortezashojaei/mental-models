---
id: power-laws
category: decision-making
---

# Power Laws

**Idea:** Some quantities follow a scaling relation where a fixed size ratio implies a fixed frequency ratio.

**Use when:** You suspect a specific pattern across several orders of magnitude.

```mermaid
flowchart TD
A["Threshold x"] --> B["Threshold twice x"]
B["Threshold twice x"] --> C["Quarter exceedance probability"]
```

## Apply

1. Specify a candidate range and quantity.
2. Fit the exponent and assess goodness of fit.
3. Compare alternatives such as a lognormal.

## Example

If the probability of exceeding x scales as x to the power −2, doubling the threshold quarters that probability. Check this pattern at several thresholds.

## Watch out

A straight-looking log-log plot alone provides weak evidence.

## AI instruction

> Compare candidate tail models and state when the sample cannot distinguish them. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Clauset, Shalizi and Newman, Power-Law Distributions in Empirical Data (2009).
