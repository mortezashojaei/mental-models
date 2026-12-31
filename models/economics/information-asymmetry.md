---
id: information-asymmetry
category: economics
---

# Information Asymmetry

**Idea:** Look for situations where one participant knows materially more than another.

**Use when:** uncertainty about quality or risk makes exchange inefficient.

```mermaid
flowchart TD
A[Better-informed actor] --> C[Transaction]
B[Less-informed actor] --> C
C --> D[Risk or inefficiency]
D --> E[Credible signal]
```

## Apply

1. Identify participants, decisions and hidden information.
2. Find observable signals.
3. Test whether disclosure or verification improves decisions.

## Example

A developer choosing RPC providers cannot easily compare reliability under real workloads. Reproducible measurements could reduce uncertainty.

## Watch out

Not every information gap is monetizable; information may already be cheaply available.

## AI instruction

> Identify who knows what, why the gap persists, what verifiable signal could close it, and who would benefit enough to adopt it. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

George Akerlof, The Market for Lemons (1970).
