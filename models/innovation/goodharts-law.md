---
id: goodharts-law
category: innovation
---

# Goodhart’s Law

**Idea:** Targeting a proxy can weaken its relationship with the intended outcome.

**Use when:** A success metric improves while user value stalls.

```mermaid
flowchart TD
A["Download target"] --> B["Repeated CI installs"]
B["Repeated CI installs"] --> C["Inflated counts"]
```

## Apply

1. Define the underlying outcome.
2. Find actions that improve the proxy alone.
3. Track an independent guardrail.

## Example

Rewarding package downloads encourages repeated CI installs. Track distinct projects with sustained use alongside download volume.

## Watch out

A widening gap may reflect measurement changes rather than gaming.

## AI instruction

> Identify a cheap way the proxy could rise without real progress and specify an independent outcome check. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Goodhart, Problems of Monetary Management: The U.K. Experience (1975).
