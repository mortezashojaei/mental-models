---
id: architectural-innovation
category: innovation
---

# Architectural Innovation

**Idea:** Rearranging connections between familiar components can create a new capability.

**Use when:** Components work well individually but handoffs limit results.

```mermaid
flowchart TD
A["Same validator"] --> B["After deployment"]
A["Same validator"] --> C["Before deployment"]
```

## Apply

1. Map current interfaces.
2. Hold components fixed while changing one connection.
3. Compare system performance and integration cost.

## Example

A validator runs after deployment. Running the same validator on release candidates catches issues earlier if candidate and production inputs match.

## Watch out

A new connection can violate assumptions embedded in the old architecture.

## AI instruction

> Compare current and proposed component graphs and test one changed interface for hidden dependencies. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Henderson and Clark, Architectural Innovation (1990).
