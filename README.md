# Mental Models

A compact, executable collection of mental models for humans and AI agents. A model is a lens for finding better evidence and decisions, not a shortcut to certainty.

## How to use

- **Human:** pick a model, learn it in a minute, apply it to a real problem.
- **AI:** read [AGENTS.md](AGENTS.md), select relevant models from the index, then apply their instructions to evidence.

```mermaid
flowchart LR
A[Problem] --> B[Choose a lens]
B --> C[Gather evidence]
C --> D[Apply and challenge]
D --> E[Decision or test]
```

## Models

### Reasoning

| Model | When to use |
| --- | --- |
| [First Principles](models/reasoning/first-principles.md) | When conventions may hide a cheaper or simpler solution. |
| [Inversion](models/reasoning/inversion.md) | When a plan seems plausible but has hidden failure paths. |
| [Second-Order Thinking](models/reasoning/second-order-thinking.md) | When a change alters incentives, workloads, or system behavior over time. |
| [Analogical Reasoning](models/reasoning/analogical-reasoning.md) | When familiar solutions fail or an unfamiliar market needs exploration. |
| [Falsification](models/reasoning/falsification.md) | When evaluating a promising claim or opportunity. |

### Decision making

| Model | When to use |
| --- | --- |
| [Opportunity Cost](models/decision-making/opportunity-cost.md) | When choosing between projects, investments of time, or features. |
| [Expected Value](models/decision-making/expected-value.md) | When alternatives have uncertain payoffs and repeated or comparable risks. |
| [Bayesian Updating](models/decision-making/bayesian-updating.md) | When evaluating uncertain claims with a meaningful prior. |
| [Value of Information](models/decision-making/value-of-information.md) | When research could continue indefinitely or uncertainty blocks action. |

### Economics

| Model | When to use |
| --- | --- |
| [Transaction Costs](models/economics/transaction-costs.md) | When repeated coordination or integration work creates friction. |
| [Information Asymmetry](models/economics/information-asymmetry.md) | When uncertainty about quality or risk makes exchange inefficient. |
| [Externalities](models/economics/externalities.md) | When the actor making a decision does not bear all its consequences. |
| [Incentive Alignment](models/economics/incentive-alignment.md) | When participants' goals differ or a system relies on cooperation. |

### Systems thinking

| Model | When to use |
| --- | --- |
| [Theory of Constraints](models/systems/theory-of-constraints.md) | When improving individual components does not improve the outcome. |
| [Feedback Loops](models/systems/feedback-loops.md) | When growth, decline, oscillation or recurring issues are self-reinforcing. |
| [Pareto Principle](models/systems/pareto-principle.md) | When resources are limited and causes have uneven impact. |

### Strategy

| Model | When to use |
| --- | --- |
| [Unbundling](models/strategy/unbundling.md) | When a product contains functionality others repeatedly need without the rest of its stack. |
| [Jobs to Be Done](models/strategy/jobs-to-be-done.md) | When designing products or researching adoption. |
| [Comparative Advantage](models/strategy/comparative-advantage.md) | When deciding how to divide work among people, teams or agents. |

## Add a model

Use [TEMPLATE.md](TEMPLATE.md). Prefer one distinct mechanism per file, a concrete example and a meaningful diagram. Keep explanations short; include a named source and limitations.
