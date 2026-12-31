---
id: coordination-games
category: game-theory
---

# Coordination Games

**Idea:** Matching others can matter more than the specific convention chosen.

**Use when:** Compatible options stall because nobody wants to move first.

```mermaid
flowchart TD
A["Shared cutover"] --> B["Producer ready"]
A["Shared cutover"] --> C["Consumer ready"]
```

## Apply

1. Identify compatible combinations.
2. Estimate mismatch costs.
3. Choose a shared signal or transition window.

## Example

Two services support either encoding. A published cutover date plus a dual-read period reduces the chance of a mismatch.

## Watch out

A common signal cannot resolve genuinely opposed interests.

## AI instruction

> Map compatibility across choices and propose a focal convention with a fallback. Cite the evidence, flag assumptions and suggest the next test.

## Further reading

Schelling, The Strategy of Conflict (1960).
