---
id: expected-value
category: decision-making
---

# Expected Value

**Idea:** Weight the outcomes of an uncertain decision by their probabilities.

**Use when:** alternatives have uncertain payoffs and repeated or comparable risks.

```mermaid
flowchart TD
A[Choice] --> B[Outcome A]
A --> C[Outcome B]
B --> D[Probability-weighted payoff]
C --> D
```

## Apply

1. Enumerate outcomes.
2. Assign probability ranges.
3. Multiply each payoff by probability.
4. Sum and stress-test estimates.
5. Consider asymmetric losses separately.

## Example

A proposal could generate high adoption with low probability. Compare its expected benefit and maintenance cost against a smaller reliable contribution.

## Watch out

Expected value alone ignores ruin risk, utility, dependence and uncertain probability estimates.

## AI instruction

> Estimate outcome ranges and probabilities using explicit assumptions. Calculate expected value and sensitivity; flag downside constraints. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

John von Neumann and Oskar Morgenstern, Theory of Games and Economic Behavior (1944).
