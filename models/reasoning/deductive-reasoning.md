---
id: deductive-reasoning
category: reasoning
---

# Deductive Reasoning

**Idea:** Derive what must follow if the stated premises hold.

**Use when:** A guarantee depends on a chain of rules.

```mermaid
flowchart TD
A["All acknowledgments require storage"] --> C["Event A stored"]
B["Event A acknowledged"] --> C["Event A stored"]
```

## Apply

1. Write each premise with its scope.
2. Derive the required consequence.
3. Try to construct a case satisfying every premise while violating the conclusion.

## Example

Every accepted event is persisted before acknowledgment. Event A was acknowledged. Persistence follows only if the rule covers that acknowledgment path.

## Watch out

Valid logic can start from a false premise.

## AI instruction

> State the premises, test entailment with a counterexample, and identify which premise needs verification. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Copi, Cohen and McMahon, Introduction to Logic (2011).
