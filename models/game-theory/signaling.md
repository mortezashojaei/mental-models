---
id: signaling
category: game-theory
---

# Signaling

**Idea:** An observable action can reveal private information when imitation is harder for some types.

**Use when:** Quality claims sound identical.

```mermaid
flowchart TD
A["Same rebate promise"] --> B["Few expected payouts"]
A["Same rebate promise"] --> C["Many expected payouts"]
```

## Apply

1. Define the hidden quality.
2. Compare signal costs across types.
3. Check whether the weaker type still benefits from imitation.

## Example

A reliable provider can afford a meaningful uptime rebate more easily than an unreliable one if outages are independently measured.

## Watch out

A cap or unenforced claim can make imitation cheap.

## AI instruction

> Compare the cost of sending the same signal for two types and test whether it separates them. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Spence, Job Market Signaling (1973).
