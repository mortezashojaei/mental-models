---
id: real-options
category: decision-making
---

# Real Options

**Idea:** A staged commitment can preserve the right to expand after learning.

**Use when:** Investment is hard to reverse and new evidence is coming.

```mermaid
flowchart TD
A["Prototype"] --> B["Expand if shared"]
A["Prototype"] --> C["Stop if incompatible"]
```

## Apply

1. Identify a reversible first step.
2. Specify what it reveals and when.
3. Compare flexibility with delay and pilot costs.

## Example

A two-day adapter prototype can reveal whether three integrations fit one interface before a month of implementation. Stop if each needs distinct semantics.

## Watch out

A pilot has little option value if its result cannot change the next step.

## AI instruction

> Design a staged decision with a price, expiry and explicit exercise condition. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Dixit and Pindyck, Investment Under Uncertainty (1994).
