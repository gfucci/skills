---
name: design-patterns
description: "Use for SDD TechSpecs, questions about design patterns, and code changes that are complex or affect the business domain. Guides brainstorming, implementation, and refactoring with examples in the project's language."
---

# Design patterns

> This skill is based on public articles about design patterns from [Refactoring.Guru](https://refactoring.guru/design-patterns/catalog).

For conceptual questions, consult only the references for the patterns mentioned. Before making decisions about the code or defining the architecture in a TechSpec, identify the business rule, what varies, and what must stay the same. Check the affected callers, contracts, and tests.

## Choose a reference

For complex changes or changes that affect the domain, scan the filenames in all three subdirectories of `references/`. Open only the references for patterns that address the problem.

- [Creational](references/creational/) patterns help decide how to create objects and choose between variants.
- [Structural](references/structural/) patterns help combine objects or make interfaces compatible.
- [Behavioral](references/behavioral/) patterns help distribute responsibilities, coordinate actions, or vary algorithms.

Each reference, such as [Factory Method](references/creational/factory-method.md), links to an **Overview** and lists examples by language.

Use the programming language specified in the request. Otherwise, identify the language of the code in question. In projects that use multiple languages, make this choice for each module.

Open examples only from the matching row. If it has a single example, use it even if it is conceptual. If the language is unclear or the pattern has no examples in that language, use the **PHP** row, which offers both conceptual and real-world examples. Keep the implementation in the module's language.

| Request | What to read |
| --- | --- |
| Question, brainstorming, business rule, or TechSpec design | Read the **Overview**. If code would help, prefer the **Conceptual example**. |
| Direct implementation or refactoring | Prefer the **Real-world example** or the closest variant in the same row. Adapt the responsibilities to the project's contracts. |
| In-depth comparison with existing code | Compare the pattern's intent and structure in the **Overview** with the relevant examples in the selected row and the existing code. |

## Make a decision

For each candidate, always read **Pros and Cons** (`#pros-cons`) in the **Overview**. Evaluate each trade-off against the current code and the simplest solution. Recommend or apply a pattern only if its concrete benefits outweigh the cost of adding and maintaining classes, dependencies, and tests. If no pattern is worth the cost, explain why.

- **Design consultation** — Present at least two viable options, compare their trade-offs, and recommend one based on the code. The user makes the final decision. In a TechSpec or ADR, distinguish a proposal from a confirmed decision.
  Both options can be simple. For a single `if`, compare keeping the condition inline with extracting a method named after the rule. Introducing State or Strategy classes just to eliminate that `if` would be excessive.
- **Direct implementation** — Respect prior decisions and implement them without presenting alternatives or asking for approval again. Follow the selected example or use the simple solution if no pattern is justified.

## Refactoring

When refactoring code, create or update `.refacs/<slug>.md` at the repository root for the next agent. Record the problem, affected files and symbols, the decision and its rationale, the behavior to preserve, the steps in order, and the tests to verify the result. Distinguish completed work from remaining tasks and open decisions.
