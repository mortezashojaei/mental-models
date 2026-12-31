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

A tool has a 25% chance of saving 80 hours and a 75% chance of saving none. Maintenance takes 12 hours either way. The expected net saving is 0.25 × 80 − 12 = 8 hours. A certain saving of 10 hours wins on this measure.

## Watch out

An average can hide an unacceptable loss. Check whether the downside is tolerable and how much the probability estimate can change before the decision flips.

## AI instruction

> Estimate outcome ranges and probabilities using explicit assumptions. Calculate expected value and sensitivity; flag downside constraints. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

OpenStax, Introductory Statistics 2e, section 4.2, Mean or Expected Value and Standard Deviation.
