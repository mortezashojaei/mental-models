# Using this library

This repository contains cognitive tools, not facts about the user's task. Use them to guide evidence collection and decision making.

1. Identify the actual goal, constraints, unknowns and required decision.
2. Read index.json or the topic tables in README.md. Select one to three models based on their mechanism and use conditions; do not apply all models by default.
3. Read the selected model files. Apply their steps to the task's actual evidence (code, logs, data, documents, or primary sources).
4. Distinguish observations, assumptions and hypotheses. Record missing information and look for disconfirming evidence. Do not invent statistics, evidence, demand or market opportunities.
5. Compare alternatives with a baseline and account for costs, incentives and uncertainty. If multiple lenses conflict, explain why.
6. Return actionable findings with references, confidence, and the cheapest next test. If no meaningful finding survives, state that plainly.

For opportunity discovery, prefer verified repeated pain, observable behavior, economic rationale, and a feasible next action over speculative ideas.

When editing: keep one model per file, consistent front matter, a readable Mermaid diagram, and all headings from TEMPLATE.md. Only add distinct mechanisms; update README.md and index.json, then run `python3 scripts/check.py`.
