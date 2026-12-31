---
id: feedback-loops
category: systems
---

# Feedback Loops

**Idea:** Explain how outputs feed back into a system's future behavior.

**Use when:** growth, decline, oscillation or recurring issues are self-reinforcing.

```mermaid
flowchart TD
A[Adoption] --> B[Contributors]
B --> C[Documentation quality]
C --> A
B --> D[Review backlog]
D --> E[Longer review times]
E -->|discourages participation| B
```

## Apply

1. Map variables and links.
2. Identify reinforcing or balancing loops.
3. Account for delays.
4. Test interventions.

## Example

More contributors can improve documentation, which attracts contributors. Growing review queues can instead slow merges and discourage participation.

## Watch out

A loop is a causal hypothesis; correlation does not validate a feedback relationship.

## AI instruction

> Map reinforcing and balancing loops, note delays and evidence, and choose one intervention that affects a significant loop. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Donella H. Meadows, Thinking in Systems (2008).
