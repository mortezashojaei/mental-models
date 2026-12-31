---
id: reference-class-forecasting
category: decision-making
---

# Reference Class Forecasting

**Idea:** Start a forecast with outcomes from comparable past cases.

**Use when:** An inside estimate relies on an optimistic plan.

```mermaid
flowchart TD
A["Comparable migrations"] --> B["Five week median"]
B["Five week median"] --> C["Project adjustment"]
```

## Apply

1. Define similarity before viewing results.
2. Collect completed and failed cases.
3. Use the distribution and justify adjustments.

## Example

A migration plan says two weeks. Similar migrations took 2, 4, 5, 7 and 12 weeks. Start with the five-week median and investigate the long case.

## Watch out

Excluding abandoned projects understates failure risk.

## AI instruction

> List inclusion rules, the observed range and evidence for departing from the baseline. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Flyvbjerg, From Nobel Prize to Project Management (2006).
