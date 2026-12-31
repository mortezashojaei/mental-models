---
id: arbitrage
category: economics
---

# Arbitrage

**Idea:** Equivalent claims can carry different prices across venues.

**Use when:** Two quotes appear to offer a spread.

```mermaid
flowchart TD
A["Gross spread 2"] --> B["Costs 2"]
B["Costs 2"] --> C["Net spread 0"]
```

## Apply

1. Match units, rights and settlement times.
2. Check simultaneous executable size on both sides.
3. Subtract all costs and identify residual exposure.

## Example

A unit costs 100 on one venue and sells for 102 elsewhere. Fees of 1 and delivery of 1 erase the spread.

## Watch out

Delayed execution or uncertain delivery leaves risk. A quote alone establishes little.

## AI instruction

> Reconcile both legs at matched size and time. Report net spread and every unverified execution condition. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Shleifer and Vishny, The Limits of Arbitrage (1997).
