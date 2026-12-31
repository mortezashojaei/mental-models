---
id: stocks-and-flows
category: systems
---

# Stocks and Flows

**Idea:** A quantity accumulates through the difference between inflows and outflows.

**Use when:** A backlog grows despite faster processing.

```mermaid
flowchart TD
A["Opening 40"] --> B["Net inflow 10"]
B["Net inflow 10"] --> C["Closing 50"]
```

## Apply

1. Define the stock and units.
2. Measure all flows over one interval.
3. Reconcile opening and closing levels.

## Example

A queue starts at 40, receives 90 jobs and completes 80. It ends at 50 even though completions rose.

## Watch out

Dropped or reclassified items count as flows too.

## AI instruction

> Reconcile the stock balance and flag unexplained changes. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Meadows, Thinking in Systems (2008).
