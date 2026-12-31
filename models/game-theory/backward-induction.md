---
id: backward-induction
category: game-theory
---

# Backward Induction

**Idea:** Solve a finite sequence of choices from the final decision backward.

**Use when:** Later responses determine whether an earlier move works.

```mermaid
flowchart TD
A["Buyer can renegotiate"] --> B["Builder anticipates loss"]
B["Builder anticipates loss"] --> C["Deposit requested"]
```

## Apply

1. Draw the order of moves.
2. Select optimal actions at the last decision nodes.
3. Replace each node with its outcome and repeat.

## Example

After a custom build, a buyer can renegotiate because the work has no other use. Anticipating this, the builder requests a deposit upfront.

## Watch out

Hidden information, ties and uncertain responses can change the result.

## AI instruction

> Show the terminal choices and the earlier decision implied by each credible response. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Osborne, An Introduction to Game Theory (2004).
