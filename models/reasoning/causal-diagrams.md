---
id: causal-diagrams
category: reasoning
---

# Causal Diagrams

**Idea:** Map assumed causal paths before choosing what to control for.

**Use when:** Variables may share a cause or mediate an effect.

```mermaid
flowchart TD
A["Team experience"] --> B["Tracing adoption"]
A["Team experience"] --> C["Faster resolution"]
B -->|effect under study| C
```

## Apply

1. Draw arrows from causes to effects.
2. Identify common causes and variables affected by treatment.
3. Choose controls for the specific effect of interest.

## Example

Experienced teams both adopt tracing sooner and resolve incidents faster. Compare teams of similar experience before attributing speed to tracing.

## Watch out

Conditioning on a shared effect can introduce bias. Arrows need justification.

## AI instruction

> Draw the causal graph, justify each adjustment and flag unmeasured common causes. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Pearl, Glymour and Jewell, Causal Inference in Statistics: A Primer (2016).
