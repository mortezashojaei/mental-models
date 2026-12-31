---
id: minimax-regret
category: decision-making
---

# Minimax Regret

**Idea:** Choose the option whose worst shortfall from the best available choice is smallest.

**Use when:** Scenarios are credible but probabilities are hard to defend.

```mermaid
flowchart TD
A["Small worst regret 6"] --> C["Choose large"]
B["Large worst regret 5"] --> C["Choose large"]
```

## Apply

1. Tabulate payoffs per scenario.
2. Subtract each payoff from its column maximum.
3. Minimize the largest regret per option.

## Example

Small and large plans pay 8 and 3 under low demand, 9 and 15 under high demand. Worst regrets are 6 and 5. Choose large by this rule.

## Watch out

An implausible extreme can dominate the decision.

## AI instruction

> Show the payoff matrix, regret matrix and worst regret per action. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Savage, The Theory of Statistical Decision (1951).
