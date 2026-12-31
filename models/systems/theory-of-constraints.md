---
id: theory-of-constraints
category: systems
---

# Theory of Constraints

**Idea:** Improve the bottleneck that limits throughput of the whole system.

**Use when:** improving individual components does not improve the outcome.

```mermaid
flowchart TD
A[Input] --> B[Stage A]
B --> C[Constraint]
C --> D[Stage C]
D --> E[Output]
```

## Apply

1. Define the system goal.
2. Measure flow across stages.
3. Identify the active constraint.
4. Improve it before optimizing other stages.
5. Repeat.

## Example

A relayer's throughput may be limited by signature capacity, not RPC latency. Measure queues and utilization before optimizing the faster components.

## Watch out

The bottleneck can move after improvement; local efficiency is not overall throughput.

## AI instruction

> Map the pipeline with evidence, identify the binding constraint, propose one experiment and estimate the resulting throughput. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Eliyahu M. Goldratt and Jeff Cox, The Goal (1984).
