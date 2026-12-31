---
id: functional-fixedness
category: innovation
---

# Functional Fixedness

**Idea:** Familiar uses can hide other functions of an existing resource.

**Use when:** A design seems to require buying a new component.

```mermaid
flowchart TD
A["Fixture archive"] --> B["Regression testing"]
A["Fixture archive"] --> C["Compatibility history"]
```

## Apply

1. Describe existing assets without product names.
2. List their physical or informational properties.
3. Match a property to the unmet requirement.

## Example

A test fixture archive also records historical interface changes. Try deriving a compatibility timeline from it before creating another dataset.

## Watch out

A repurposed asset may lack coverage or permission for the new use.

## AI instruction

> Inventory assets by capability and test one unconventional reuse against the actual requirement. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Duncker, On Problem-Solving (1945).
