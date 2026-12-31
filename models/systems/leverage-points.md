---
id: leverage-points
category: systems
---

# Leverage Points

**Idea:** Changing a rule or information path can shift system behavior broadly.

**Use when:** Repeated local fixes leave the same pattern intact.

```mermaid
flowchart TD
A["Visible queue delay"] --> B["Producers defer work"]
B["Producers defer work"] --> C["Peak load falls"]
```

## Apply

1. Trace the rule behind recurring decisions.
2. Compare changing a parameter with changing the rule.
3. Pilot and monitor downstream effects.

## Example

Instead of repeatedly increasing queue capacity, expose wait time to producers so they can defer optional jobs.

## Watch out

A powerful intervention may also amplify unintended effects.

## AI instruction

> Rank interventions by mechanism, reach and reversibility. Name an early warning metric. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Meadows, [Leverage Points: Places to Intervene in a System](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/) (1999).
