---
id: amdahls-law
category: systems
---

# Amdahl’s Law

**Idea:** The unchanged share of a fixed workload limits total speedup.

**Use when:** A component benchmark promises a dramatic gain.

```mermaid
flowchart TD
A["Unchanged 80 percent"] --> C["Total runtime 85 percent"]
B["New parsing 5 percent"] --> C["Total runtime 85 percent"]
```

## Apply

1. Profile the fraction of elapsed time affected.
2. Divide that fraction by the proposed speedup.
3. Add the unchanged fraction and invert.

## Example

Parsing takes 20% of runtime. Making it four times faster leaves 0.8 + 0.2/4 = 0.85 of runtime, or about 1.18× overall speedup.

## Watch out

Workload changes and new overhead can invalidate the estimate.

## AI instruction

> Calculate whole-task speedup and the upper bound if the optimized part became free. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Amdahl, Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities (1967).
