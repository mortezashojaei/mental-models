---
id: jobs-to-be-done
category: strategy
---

# Jobs to Be Done

**Idea:** Understand the progress users seek, rather than assuming demand for a feature.

**Use when:** designing products or researching adoption.

```mermaid
flowchart TD
A[User situation] --> B[Desired progress]
B --> C[Existing workaround]
C --> D[Better solution]
```

## Apply

1. Identify a specific situation and desired progress.
2. Examine existing substitutes and struggles.
3. Infer the underlying job.
4. Validate with behavior.

## Example

A developer may not want another SDK; they want reliable transaction delivery without becoming an expert in chain-specific failure modes.

## Watch out

Stated preference is not the same as demonstrated demand.

## AI instruction

> Identify the user's context, desired progress, substitutes and evidence of struggle. Propose a solution only after validating the job. Return evidence, assumptions, and a next test. If evidence is missing, say so.

## Further reading

Clayton M. Christensen et al., Competing Against Luck (2016).
