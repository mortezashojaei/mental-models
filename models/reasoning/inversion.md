---
id: inversion
category: reasoning
---

# Inversion

**Idea:** Work backward from failure to discover what must be prevented.

**Use when:** a plan seems plausible but has hidden failure paths.

```mermaid
flowchart TD
A[Desired outcome] --> B[Define failure]
B --> C[Find causes]
C --> D[Prevent causes]
```

## Apply

1. Define failure concretely.
2. Identify necessary or sufficient causes.
3. Remove or mitigate causes.
4. Check remaining downside.

## Example

For an open-source library, ask why teams would refuse to adopt it: incompatible API, maintenance risk, or migration cost. Address the strongest barrier first.

## Watch out

Avoid confusing the absence of failure with guaranteed success.

## AI instruction

> Define what failure would look like. Identify likely causes using evidence, propose prevention, and name what remains uncertain. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Farnam Street, [Inversion: The Power of Avoiding Stupidity](https://fs.blog/inversion/).
