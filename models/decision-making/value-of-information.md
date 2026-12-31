---
id: value-of-information
category: decision-making
---

# Value of Information

**Idea:** Choose evidence by how much it can improve a decision relative to collection cost.

**Use when:** research could continue indefinitely or uncertainty blocks action.

```mermaid
flowchart TD
A[Uncertain decision] --> B[Possible evidence]
B --> C[Would decision change?]
C --> D[Compare value with cost]
```

## Apply

1. Identify the decision and uncertain variables.
2. Estimate how possible findings would change the choice.
3. Compare research cost.
4. Acquire the most useful evidence.

## Example

Before implementing a library, inspect three repositories with repeated workarounds or ask maintainers about migration. This may be more valuable than more feature design.

## Watch out

Information with no ability to change the decision has little decision value, even if interesting.

## AI instruction

> Identify the evidence that would most change the decision, its collection cost, and the cheapest discriminating test. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Ronald A. Howard, Information Value Theory (1966).
