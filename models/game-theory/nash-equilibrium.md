---
id: nash-equilibrium
category: game-theory
---

# Nash Equilibrium

**Idea:** A strategy profile is stable if nobody gains by changing alone.

**Use when:** Each actor’s best choice depends on others.

```mermaid
flowchart TD
A["Shared format"] --> B["Stay compatible"]
A["Shared format"] --> C["Switch alone and lose"]
```

## Apply

1. List players, moves and payoffs.
2. Hold others fixed and test each unilateral deviation.
3. Mark profiles with no profitable deviation.

## Example

Two teams both prefer a common format over a mismatch. Either shared format can be stable even if one is faster.

## Watch out

Stability implies neither efficiency nor uniqueness.

## AI instruction

> Produce a payoff table, mark best responses and report all pure equilibria or their absence. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Nash, Equilibrium Points in N-Person Games (1950).
