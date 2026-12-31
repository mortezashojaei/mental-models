---
id: unbundling
category: strategy
---

# Unbundling

**Idea:** Extract a valuable capability from a larger system when separate use creates enough additional value.

**Use when:** a product contains functionality others repeatedly need without the rest of its stack.

```mermaid
flowchart TD
A[Large product] --> B[Reusable capability]
B --> C[Independent interface]
C --> D[New users]
```

## Apply

1. Find a recurring embedded capability.
2. Confirm independent users and dependencies.
3. Design a narrow boundary.
4. Test demand and switching costs.

## Example

Several frameworks include a private nonce-management component. A standalone utility may be useful if teams can integrate it without importing the frameworks.

## Watch out

A capability may rely on surrounding context or lose distribution when separated.

## AI instruction

> Find repeated or independently demanded capabilities in actual projects, verify portable boundaries, and compare maintenance and adoption costs. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

John Hagel III and Marc Singer, Unbundling the Corporation (Harvard Business Review, 1999).
