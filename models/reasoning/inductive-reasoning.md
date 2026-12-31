---
id: inductive-reasoning
category: reasoning
---

# Inductive Reasoning

**Idea:** Generalize cautiously from sampled observations to a wider population.

**Use when:** A pattern might extend beyond the cases inspected.

```mermaid
flowchart TD
A["Popular SDKs"] --> B["Provisional pattern"]
B["Provisional pattern"] --> C["Independent sample"]
```

## Apply

1. Specify the target population.
2. Check how cases entered the sample.
3. Test the pattern on previously unseen cases.

## Example

Ten popular SDKs all retry failed calls. Sample smaller SDKs and different languages before claiming that retries are standard across the ecosystem.

## Watch out

A large convenience sample can repeat the same selection bias.

## AI instruction

> Report the sampling frame, observed frequency and a holdout that could overturn the generalization. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

John Stuart Mill, A System of Logic (1843).
