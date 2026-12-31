---
id: falsification
category: reasoning
---

# Falsification

**Idea:** Try to disprove a hypothesis instead of collecting only supporting evidence.

**Use when:** evaluating a promising claim or opportunity.

```mermaid
flowchart TD
A[Hypothesis] --> B[Predict disconfirming evidence]
B --> C[Seek evidence]
C --> D[Revise or retain]
```

## Apply

1. Write a specific hypothesis.
2. Define observations that would contradict it.
3. Seek adverse evidence.
4. Update or discard the hypothesis.

## Example

Hypothesis: teams would pay for a hosted RPC monitoring product. Search for teams solving this free with existing tooling and test actual willingness to pay.

## Watch out

Failure to disprove a hypothesis is not proof that it is true.

## AI instruction

> State a falsifiable hypothesis, search for the strongest contradictory evidence, and revise confidence without inventing evidence. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Karl Popper, The Logic of Scientific Discovery (1959 English edition).
