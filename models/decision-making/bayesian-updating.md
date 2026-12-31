---
id: bayesian-updating
category: decision-making
---

# Bayesian Updating

**Idea:** Adjust confidence when new evidence is more or less likely under a hypothesis.

**Use when:** evaluating uncertain claims with a meaningful prior.

```mermaid
flowchart TD
A[Prior belief] --> C[Update]
B[Evidence and likelihood] --> C
C --> D[Posterior belief]
```

## Apply

1. State the hypothesis and prior.
2. Estimate how likely evidence is under it and alternatives.
3. Update.
4. Report sensitivity.

## Example

A maintainer repeatedly requesting a feature increases confidence in real demand more than a single anonymous upvote.

## Watch out

Do not invent numeric probabilities; dependent observations must not be counted independently.

## AI instruction

> State a prior range, describe evidence likelihood under rival hypotheses, update confidence, and identify the next high-value observation. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Thomas Bayes, An Essay towards Solving a Problem in the Doctrine of Chances (1763).
