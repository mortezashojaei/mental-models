---
id: design-of-experiments
category: innovation
---

# Design of Experiments

**Idea:** Vary factors systematically to separate their effects and detect interactions.

**Use when:** Several changes might work only in combination.

```mermaid
flowchart TD
A["Batch size"] --> C["Four test conditions"]
B["Cache setting"] --> C["Four test conditions"]
```

## Apply

1. Choose factors, levels and a response.
2. Randomize and replicate feasible combinations.
3. Compare each effect across levels of the other factor.

## Example

Test caching on and off with small and large batches. If caching saves 2 ms for small batches and 20 ms for large ones, the interaction contrast is 18 ms.

## Watch out

Uncontrolled warm-up or run order can masquerade as interaction.

## AI instruction

> Specify the run matrix, randomization, replication and the contrast that tests the interaction. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Montgomery, [Design and Analysis of Experiments, 10th ed.](https://www.wiley.com/en-us/shop/general-introductory-industrial-engineering/design-and-analysis-of-experiments-10th-edition-p-9781119492443) (2019).
