---
id: fat-tailed-distributions
category: decision-making
---

# Fat-Tailed Distributions

**Idea:** Rare extremes can contribute disproportionately to aggregate outcomes.

**Use when:** A few large events dominate historical losses.

```mermaid
flowchart TD
A["Many incidents 99 minutes"] --> C["Total 999 minutes"]
B["One incident 900 minutes"] --> C["Total 999 minutes"]
```

## Apply

1. Inspect extreme observations and exceedance rates.
2. Stress-test events beyond the sample.
3. Estimate exposure with and without caps.

## Example

One 900-minute outage exceeds 99 outages of one minute combined. Test whether recovery plans survive a still longer failure.

## Watch out

One extreme observation cannot establish a tail distribution.

## AI instruction

> Report concentration and stress scenarios separately from any statistical claim about tail shape. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Taleb, Statistical Consequences of Fat Tails (2020).
