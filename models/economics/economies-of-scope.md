---
id: economies-of-scope
category: economics
---

# Economies of Scope

**Idea:** Sharing resources across different products can reduce their combined cost.

**Use when:** Adjacent products need similar inputs.

```mermaid
flowchart TD
A["Separate cost 130"] --> C["Saving 30"]
B["Joint cost 100"] --> C["Saving 30"]
```

## Apply

1. Estimate separate delivery costs.
2. Estimate joint costs including coordination.
3. Compare identical service levels.

## Example

Two data feeds cost 70 and 60 separately. A shared ingestion pipeline costs 100 including isolation, saving 30 per month.

## Watch out

Shared failures and diverging requirements can outweigh the saving.

## AI instruction

> Compare joint versus standalone costs and identify the exact reusable input. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Panzar and Willig, Economies of Scope (1981).
