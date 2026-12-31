---
id: sensitivity-analysis
category: decision-making
---

# Sensitivity Analysis

**Idea:** Vary uncertain inputs to see which ones change the decision.

**Use when:** An estimate depends on fragile assumptions.

```mermaid
flowchart TD
A["Fixed cost 600"] --> B["Margin 3 needs 200"]
A["Fixed cost 600"] --> C["Margin 2 needs 300"]
```

## Apply

1. Define a decision threshold.
2. Vary each input over defensible bounds.
3. Test plausible joint movements.

## Example

A service costs 600 monthly and earns 3 per account after usage costs. At 200 accounts it breaks even. At 2 per account it needs 300.

## Watch out

One-at-a-time changes can miss interactions.

## AI instruction

> Return switching thresholds and a joint scenario that reverses the choice. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Saltelli et al., Global Sensitivity Analysis: The Primer (2008).
