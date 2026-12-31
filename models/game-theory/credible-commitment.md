---
id: credible-commitment
category: game-theory
---

# Credible Commitment

**Idea:** A promise gains force when future incentives or feasible actions change.

**Use when:** A counterparty expects a later reversal.

```mermaid
flowchart TD
A["Early withdrawal"] --> B["Contract remedy"]
B["Contract remedy"] --> C["Higher reversal cost"]
```

## Apply

1. Identify the tempting reversal.
2. Find a visible constraint that raises its cost.
3. Check who can undo that constraint.

## Example

An API provider promises a year of compatibility. A customer-controlled renewal option with a specified remedy makes early withdrawal costly.

## Watch out

Commitments sacrifice flexibility and depend on enforceability.

## AI instruction

> Compare incentives before and after the commitment and identify the cheapest escape route. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Schelling, The Strategy of Conflict (1960).
