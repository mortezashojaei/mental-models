---
id: survivorship-bias
category: cognitive-psychology
---

# Survivorship Bias

**Idea:** Observing only cases that remain visible can distort success estimates.

**Use when:** Examples come from winners or active projects.

```mermaid
flowchart TD
A["One hundred launches"] --> B["Ten survivors"]
A["One hundred launches"] --> C["Ninety omitted"]
```

## Apply

1. Define the original entry cohort.
2. Recover inactive and failed cases.
3. Recalculate using the original denominator.

## Example

Eight of ten surviving plugins have sponsors. If 100 launched and none of the others were sponsored, only 8% of launches secured sponsorship.

## Watch out

Missing cases may have unknown outcomes. Report bounds.

## AI instruction

> Reconstruct the entry cohort and quantify how missing outcomes change the rate. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Wald, [A Method of Estimating Plane Vulnerability Based on Damage of Survivors](https://jhanley.biostat.mcgill.ca/bios601/CandH-ch0102/WaldAircraft.pdf) (1943).
