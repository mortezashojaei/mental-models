---
id: externalities
category: economics
---

# Externalities

**Idea:** Identify costs or benefits that a decision imposes on people outside the transaction.

**Use when:** the actor making a decision does not bear all its consequences.

```mermaid
flowchart TD
A[Actor decision] --> B[Private outcome]
A --> C[Third-party effect]
C --> D[Unpriced cost or benefit]
```

## Apply

1. Map the decision maker and affected parties.
2. Identify unpriced effects.
3. Estimate magnitude.
4. Test an alignment mechanism.

## Example

A popular dependency introduces an unnecessary network request. Its maintainer sees little cost, but thousands of downstream systems absorb latency and expense.

## Watch out

A third-party effect is not automatically a profitable business opportunity.

## AI instruction

> Find a measurable externality in the available evidence; identify who bears it and a feasible mechanism to align costs and benefits. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

A. C. Pigou, The Economics of Welfare (1920).
