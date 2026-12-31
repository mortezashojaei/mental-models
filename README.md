# Mental Models

85 short guides for people and AI agents. Pick a question, try a model and check what evidence would change your mind. Examples and numbers are illustrative.

## Should we build a retry library?

Three teams wrote retry code. One retries reads, another retries payments with idempotency keys, and the third retries uploads under a strict deadline. Each spends about two hours a month maintaining it.

| | Prompt | Illustrative answer |
| --- | --- | --- |
| Before | What library could we extract? | Build a shared retry client with configurable backoff. |
| After | Which behavior is safe to share? Estimate migration payback and give a reason to stop. | Share the delay calculation. Keep retry decisions with each team. A payment replay may duplicate a charge if the key changes. |

[Unbundling](models/strategy/unbundling.md) isolates the shared behavior. [Switching costs](models/economics/switching-costs.md) put a limit on the investment. If migration takes 24 team-hours in total and the shared code saves half of the six hours each month, payback takes eight months before ongoing upkeep.

**First test** — Run the three teams’ existing timing tests against one delay function. If each needs a different timing policy, keep the existing code.

## Start with a question

| Question | Suggested sequence |
| --- | --- |
| Is there demand for a standalone library? | [Lead Users](models/innovation/lead-users.md) → [Unbundling](models/strategy/unbundling.md) → [Switching Costs](models/economics/switching-costs.md) |
| Did the release cause the change? | [Causal Diagrams](models/reasoning/causal-diagrams.md) → [Counterfactual Reasoning](models/reasoning/counterfactual-reasoning.md) |
| Why is throughput flat? | [Theory of Constraints](models/systems/theory-of-constraints.md) → [Amdahl’s Law](models/systems/amdahls-law.md) |
| Which assumption should I test first? | [Sensitivity Analysis](models/decision-making/sensitivity-analysis.md) → [Value of Information](models/decision-making/value-of-information.md) |
| Why do smart teams stay stuck? | [Coordination Games](models/game-theory/coordination-games.md) → [Credible Commitment](models/game-theory/credible-commitment.md) |
| Are we measuring real adoption? | [Goodhart’s Law](models/innovation/goodharts-law.md) → [Survivorship Bias](models/cognitive-psychology/survivorship-bias.md) |

**For agents** · Read [AGENTS.md](AGENTS.md) and use [index.json](index.json) to select files by their `when` and `description` fields.

## Browse by topic

[Reasoning (10)](#reasoning) · [Decision making (12)](#decision-making) · [Economics (15)](#economics) · [Game theory (8)](#game-theory) · [Systems thinking (10)](#systems-thinking) · [Strategy (10)](#strategy) · [Cognitive psychology (10)](#cognitive-psychology) · [Innovation and discovery (10)](#innovation-and-discovery)

### Reasoning

| Model | When to use it |
| --- | --- |
| [Abductive Reasoning](models/reasoning/abductive-reasoning.md) | Several causes fit a symptom. |
| [Analogical Reasoning](models/reasoning/analogical-reasoning.md) | Familiar solutions fail or an unfamiliar market needs exploration. |
| [Causal Diagrams](models/reasoning/causal-diagrams.md) | Variables may share a cause or mediate an effect. |
| [Counterfactual Reasoning](models/reasoning/counterfactual-reasoning.md) | A before-and-after comparison looks convincing. |
| [Deductive Reasoning](models/reasoning/deductive-reasoning.md) | A guarantee depends on a chain of rules. |
| [Falsification](models/reasoning/falsification.md) | Evaluating a promising claim or opportunity. |
| [First Principles](models/reasoning/first-principles.md) | Conventions may hide a cheaper or simpler solution. |
| [Inductive Reasoning](models/reasoning/inductive-reasoning.md) | A pattern might extend beyond the cases inspected. |
| [Inversion](models/reasoning/inversion.md) | A plan seems plausible but has hidden failure paths. |
| [Second-Order Thinking](models/reasoning/second-order-thinking.md) | A change alters incentives, workloads, or system behavior over time. |

### Decision making

| Model | When to use it |
| --- | --- |
| [Bayesian Updating](models/decision-making/bayesian-updating.md) | Evaluating uncertain claims with a meaningful prior. |
| [Expected Utility](models/decision-making/expected-utility.md) | Options with similar average payoffs have different downside exposure. |
| [Expected Value](models/decision-making/expected-value.md) | Alternatives have uncertain payoffs and repeated or comparable risks. |
| [Fat-Tailed Distributions](models/decision-making/fat-tailed-distributions.md) | A few large events dominate historical losses. |
| [Minimax Regret](models/decision-making/minimax-regret.md) | Scenarios are credible but probabilities are hard to defend. |
| [Opportunity Cost](models/decision-making/opportunity-cost.md) | Choosing between projects, investments of time, or features. |
| [Power Laws](models/decision-making/power-laws.md) | You suspect a specific pattern across several orders of magnitude. |
| [Real Options](models/decision-making/real-options.md) | Investment is hard to reverse and new evidence is coming. |
| [Reference Class Forecasting](models/decision-making/reference-class-forecasting.md) | An inside estimate relies on an optimistic plan. |
| [Sensitivity Analysis](models/decision-making/sensitivity-analysis.md) | An estimate depends on fragile assumptions. |
| [Signal Detection Theory](models/decision-making/signal-detection-theory.md) | A classifier or alert system creates costly errors. |
| [Value of Information](models/decision-making/value-of-information.md) | Research could continue indefinitely or uncertainty blocks action. |

### Economics

| Model | When to use it |
| --- | --- |
| [Adverse Selection](models/economics/adverse-selection.md) | A uniform offer attracts a skewed customer mix. |
| [Arbitrage](models/economics/arbitrage.md) | Two quotes appear to offer a spread. |
| [Diminishing Marginal Returns](models/economics/diminishing-marginal-returns.md) | A repeated investment delivers less each time. |
| [Economies of Scale](models/economics/economies-of-scale.md) | Fixed costs dominate unit economics. |
| [Economies of Scope](models/economics/economies-of-scope.md) | Adjacent products need similar inputs. |
| [Externalities](models/economics/externalities.md) | The actor making a decision does not bear all its consequences. |
| [Incentive Alignment](models/economics/incentive-alignment.md) | Participants' goals differ or a system relies on cooperation. |
| [Information Asymmetry](models/economics/information-asymmetry.md) | Uncertainty about quality or risk makes exchange inefficient. |
| [Marginal Analysis](models/economics/marginal-analysis.md) | You must decide how far to expand. |
| [Moral Hazard](models/economics/moral-hazard.md) | One party bears costs another controls. |
| [Network Effects](models/economics/network-effects.md) | A product becomes more useful as a relevant group grows. |
| [Price Elasticity of Demand](models/economics/price-elasticity-of-demand.md) | A price change may alter usage. |
| [Principal-Agent Problem](models/economics/principal-agent-problem.md) | A proxy for performance shapes a contractor’s work. |
| [Switching Costs](models/economics/switching-costs.md) | Users praise an alternative but stay put. |
| [Transaction Costs](models/economics/transaction-costs.md) | Repeated coordination or integration work creates friction. |

### Game theory

| Model | When to use it |
| --- | --- |
| [Backward Induction](models/game-theory/backward-induction.md) | Later responses determine whether an earlier move works. |
| [Coordination Games](models/game-theory/coordination-games.md) | Compatible options stall because nobody wants to move first. |
| [Credible Commitment](models/game-theory/credible-commitment.md) | A counterparty expects a later reversal. |
| [Nash Equilibrium](models/game-theory/nash-equilibrium.md) | Each actor’s best choice depends on others. |
| [Prisoner’s Dilemma](models/game-theory/prisoners-dilemma.md) | Cooperation helps both but each can gain by defecting. |
| [Public Goods Game](models/game-theory/public-goods-game.md) | Many beneficiaries expect someone else to pay. |
| [Repeated Games](models/game-theory/repeated-games.md) | Participants meet again and can observe past behavior. |
| [Signaling](models/game-theory/signaling.md) | Quality claims sound identical. |

### Systems thinking

| Model | When to use it |
| --- | --- |
| [Amdahl’s Law](models/systems/amdahls-law.md) | A component benchmark promises a dramatic gain. |
| [Delays and Overshoot](models/systems/delays-and-overshoot.md) | Control actions oscillate between extremes. |
| [Feedback Loops](models/systems/feedback-loops.md) | Growth, decline, oscillation or recurring issues are self-reinforcing. |
| [Leverage Points](models/systems/leverage-points.md) | Repeated local fixes leave the same pattern intact. |
| [Little’s Law](models/systems/littles-law.md) | You need a consistency check on queue metrics. |
| [Pareto Principle](models/systems/pareto-principle.md) | Resources are limited and causes have uneven impact. |
| [Path Dependence](models/systems/path-dependence.md) | A convention persists after its original advantage disappears. |
| [Redundancy](models/systems/redundancy.md) | A single failure can stop a critical workflow. |
| [Stocks and Flows](models/systems/stocks-and-flows.md) | A backlog grows despite faster processing. |
| [Theory of Constraints](models/systems/theory-of-constraints.md) | Improving individual components does not improve the outcome. |

### Strategy

| Model | When to use it |
| --- | --- |
| [Comparative Advantage](models/strategy/comparative-advantage.md) | Deciding how to divide work among people, teams or agents. |
| [Complementary Assets](models/strategy/complementary-assets.md) | A strong product has weak commercial traction. |
| [Creative Destruction](models/strategy/creative-destruction.md) | Technology changes the cost of a formerly scarce capability. |
| [Disruptive Innovation](models/strategy/disruptive-innovation.md) | Incumbents dismiss a cheaper product as inadequate. |
| [Exploration and Exploitation](models/strategy/exploration-and-exploitation.md) | Short-term delivery consumes all discovery time. |
| [Five Forces](models/strategy/five-forces.md) | A growing market appears attractive. |
| [Jobs to Be Done](models/strategy/jobs-to-be-done.md) | Designing products or researching adoption. |
| [Resource-Based View](models/strategy/resource-based-view.md) | You need to judge whether an advantage will last. |
| [Unbundling](models/strategy/unbundling.md) | A product contains functionality others repeatedly need without the rest of its stack. |
| [Value Chain Analysis](models/strategy/value-chain-analysis.md) | A product bundles several operations with unclear economics. |

### Cognitive psychology

| Model | When to use it |
| --- | --- |
| [Anchoring](models/cognitive-psychology/anchoring.md) | A visible estimate precedes independent judgment. |
| [Availability Heuristic](models/cognitive-psychology/availability-heuristic.md) | A vivid recent event drives prioritization. |
| [Confirmation Bias](models/cognitive-psychology/confirmation-bias.md) | A research trail contains only supportive examples. |
| [Framing Effect](models/cognitive-psychology/framing-effect.md) | A decision depends on wording. |
| [Hindsight Bias](models/cognitive-psychology/hindsight-bias.md) | A retrospective treats an incident as obvious. |
| [Loss Aversion](models/cognitive-psychology/loss-aversion.md) | People resist a trade despite apparent net benefit. |
| [Overconfidence](models/cognitive-psychology/overconfidence.md) | Forecasts sound precise but lack a track record. |
| [Status Quo Bias](models/cognitive-psychology/status-quo-bias.md) | Most users keep the preset choice. |
| [Sunk Cost Effect](models/cognitive-psychology/sunk-cost-effect.md) | Past effort is the main reason to continue. |
| [Survivorship Bias](models/cognitive-psychology/survivorship-bias.md) | Examples come from winners or active projects. |

### Innovation and discovery

| Model | When to use it |
| --- | --- |
| [Architectural Innovation](models/innovation/architectural-innovation.md) | Components work well individually but handoffs limit results. |
| [Design of Experiments](models/innovation/design-of-experiments.md) | Several changes might work only in combination. |
| [Diffusion of Innovations](models/innovation/diffusion-of-innovations.md) | A useful tool spreads slowly between teams. |
| [Discovery-Driven Planning](models/innovation/discovery-driven-planning.md) | A business case relies on untested forecasts. |
| [Effectuation](models/innovation/effectuation.md) | Demand is uncertain and resources are constrained. |
| [Functional Fixedness](models/innovation/functional-fixedness.md) | A design seems to require buying a new component. |
| [Goodhart’s Law](models/innovation/goodharts-law.md) | A success metric improves while user value stalls. |
| [Lead Users](models/innovation/lead-users.md) | Ordinary users cannot describe a future requirement. |
| [Morphological Analysis](models/innovation/morphological-analysis.md) | Ideas cluster around one familiar architecture. |
| [Revealed Preference](models/innovation/revealed-preference.md) | Survey enthusiasm conflicts with adoption. |

## Contributing

Use [TEMPLATE.md](TEMPLATE.md) for a distinct mechanism. Add the same ID and path to the index and this page. Run `python3 scripts/check.py` to check the collection.

## License

[MIT](LICENSE) covers the original guides, diagrams, index and validation script. Referenced works remain under their respective terms.
