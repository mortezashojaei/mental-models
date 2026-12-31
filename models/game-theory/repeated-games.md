---
id: repeated-games
category: game-theory
---

# Repeated Games

**Idea:** Future interactions can make cooperation worthwhile today.

**Use when:** Participants meet again and can observe past behavior.

```mermaid
flowchart TD
A["Skip review"] --> B["Save 5"]
A["Skip review"] --> C["Risk future value 20"]
```

## Apply

1. Estimate the immediate gain from breaking trust.
2. Estimate future value at risk.
3. Check how noisy observations affect responses.

## Example

A vendor can save 5 by skipping a review but risks losing renewals worth 20 in present value. Detection above 25% outweighs the saving under these assumptions.

## Watch out

Harsh responses to ambiguous signals can trigger needless retaliation.

## AI instruction

> Compute the detection threshold and design a recovery path for mistaken signals. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Axelrod, The Evolution of Cooperation (1984).
