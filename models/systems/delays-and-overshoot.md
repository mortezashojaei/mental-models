---
id: delays-and-overshoot
category: systems
---

# Delays and Overshoot

**Idea:** Acting again before prior changes take effect can push a system past its target.

**Use when:** Control actions oscillate between extremes.

```mermaid
flowchart TD
A["Slow startup"] --> B["Repeated increases"]
B["Repeated increases"] --> C["Excess capacity"]
```

## Apply

1. Measure response delay.
2. Compare delay with adjustment frequency.
3. Test smaller steps or a cooldown.

## Example

Capacity takes five minutes to start. Scaling every minute from stale readings can trigger five increases before the first takes effect.

## Watch out

A long cooldown can leave sudden demand unmet.

## AI instruction

> Overlay action times and observed effects. Estimate how many actions remain in flight. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Sterman, Business Dynamics (2000).
