---
id: discovery-driven-planning
category: innovation
---

# Discovery-Driven Planning

**Idea:** Work backward from a viable outcome to the assumptions a project must satisfy.

**Use when:** A business case relies on untested forecasts.

```mermaid
flowchart TD
A["Target 3000"] --> B["100 paying teams"]
B["100 paying teams"] --> C["Half of reachable teams"]
```

## Apply

1. Set the minimum viable result.
2. Derive required adoption and cost assumptions.
3. Attach a cheap test and stop rule to the most fragile assumption.

## Example

A tool needs 3000 monthly contribution at 30 per team. That requires 100 paying teams. With only 200 reachable teams, test whether 50% conversion is credible.

## Watch out

A spreadsheet can hide dependencies between price, conversion and reach.

## AI instruction

> Derive the required funnel from the target and identify the first assumption whose failure ends the project. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

McGrath and MacMillan, Discovery-Driven Planning (1995).
