---
id: littles-law
category: systems
---

# Little’s Law

**Idea:** In a stable system, average work in progress equals throughput times average time in the system.

**Use when:** You need a consistency check on queue metrics.

```mermaid
flowchart TD
A["Average inventory 36"] --> C["Mean time 3 days"]
B["Throughput 12 per day"] --> C["Mean time 3 days"]
```

## Apply

1. Set matching entry and exit boundaries.
2. Measure long-run averages in consistent units.
3. Compare observed work with throughput times duration.

## Example

At 12 completed reviews per day and 36 open reviews on average, mean time in system is 3 days.

## Watch out

A growing backlog or a percentile substituted for a mean distorts the estimate.

## AI instruction

> Compute the implied mean and check stability, boundaries and units. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Little, [A Proof for the Queuing Formula L = λW](https://fisherp.scripts.mit.edu/wordpress/wp-content/uploads/2015/11/ContentServer.pdf) (1961).
