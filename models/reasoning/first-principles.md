---
id: first-principles
category: reasoning
---

# First Principles

**Idea:** Rebuild a problem from constraints and facts instead of inherited assumptions.

**Use when:** conventions may hide a cheaper or simpler solution.

```mermaid
flowchart TD
A[Assumptions and facts] --> B[Extract hard constraints]
B --> C[Build alternatives]
C --> D[Test against reality]
```

## Apply

1. List known requirements and physical or logical limits.
2. Separate evidence from convention.
3. Reconstruct alternatives from the limits.
4. Test the cheapest credible alternative.

## Example

A service assumes every transaction needs a database write. Identify which invariants actually require durability, then test a smaller persisted state.

## Watch out

Do not treat unverified assumptions as fundamental truths.

## AI instruction

> Separate constraints from conventions in this task. Cite evidence for each, derive two alternatives, and specify a falsifiable test. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Aristotle, Posterior Analytics, Book I.
