---
id: prisoners-dilemma
category: game-theory
---

# Prisoner’s Dilemma

**Idea:** Individually dominant choices can leave both players worse off.

**Use when:** Cooperation helps both but each can gain by defecting.

```mermaid
flowchart TD
A["Mutual restraint 3 each"] --> B["Temptation 4"]
B["Temptation 4"] --> C["Mutual flooding 1 each"]
```

## Apply

1. Rank each player’s outcomes.
2. Check that defection wins against either opposing move.
3. Compare mutual defection with mutual cooperation.

## Example

Two clients share bandwidth. Each gets 3 by mutual restraint, 4 by flooding a restrained peer who gets 0, and 1 if both flood.

## Watch out

Many conflicts lack the required payoff ordering.

## AI instruction

> Verify the four payoffs for each player and test whether unilateral defection always pays. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Axelrod, The Evolution of Cooperation (1984).
