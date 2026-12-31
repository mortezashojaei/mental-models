---
id: redundancy
category: systems
---

# Redundancy

**Idea:** Alternative paths preserve function when one component fails.

**Use when:** A single failure can stop a critical workflow.

```mermaid
flowchart TD
A["Shared queue"] --> B["Worker A"]
A["Shared queue"] --> C["Worker B"]
```

## Apply

1. Define the required function.
2. Trace dependencies shared by backup paths.
3. Exercise failover under controlled conditions.

## Example

Two job workers use the same queue. A worker restart is covered, but a queue outage still stops both.

## Watch out

Correlated failures undermine estimates based on independence.

## AI instruction

> Map shared dependencies and propose a safe failover drill with a recovery criterion. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Kleppmann, Designing Data-Intensive Applications (2017), chapter 8.
