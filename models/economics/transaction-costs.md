---
id: transaction-costs
category: economics
---

# Transaction Costs

**Idea:** Look beyond the price of a transaction to the costs of arranging, verifying and enforcing it.

**Use when:** repeated coordination or integration work creates friction.

```mermaid
flowchart TD
A[Find and agree] --> B[Execute]
B --> C[Verify and enforce]
C --> D[Total transaction cost]
```

## Apply

1. Map participants and transaction steps.
2. Quantify search, negotiation, verification and enforcement costs.
3. Locate repeated friction.
4. Test whether a new mechanism can remove it.

## Example

Multiple wallet teams independently build transaction simulations and reconciliation. A common library may reduce integration and maintenance costs if interfaces align.

## Watch out

A new abstraction may merely move costs elsewhere; account for migration and governance.

## AI instruction

> Map actual workflows from primary sources, estimate friction, propose a mechanism that removes it, and verify adoption economics. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Ronald Coase, The Nature of the Firm (1937).
