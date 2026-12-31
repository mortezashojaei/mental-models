---
id: abductive-reasoning
category: reasoning
---

# Abductive Reasoning

**Idea:** Generate competing explanations for a surprising observation.

**Use when:** Several causes fit a symptom.

```mermaid
flowchart TD
A["Noon slowdown"] --> B["Disk saturation"]
A["Noon slowdown"] --> C["Request surge"]
```

## Apply

1. Describe the anomaly precisely.
2. Propose rival mechanisms.
3. Pick a measurement where their predictions differ.

## Example

Latency doubles only at noon. Scheduled backups predict disk contention, while lunch traffic predicts higher request counts. Compare both over the same interval.

## Watch out

A plausible story can survive simply because nobody tested its rival.

## AI instruction

> Build a cause, prediction and observation table. Identify the most discriminating missing measurement. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Stanford Encyclopedia of Philosophy, [Charles Sanders Peirce](https://plato.stanford.edu/entries/peirce/), discussion of abduction.
