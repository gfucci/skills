---
name: laravel-phpunit-best-practices
description: PHPUnit. Use when a task touches Laravel tests written with PHPUnit. Don't use when a task only touches Pest tests or production PHP without PHPUnit tests.
license: MIT. See LICENSE.txt for full terms
compatibility: Requires a Laravel project using PHPUnit 10 or later.
metadata:
  author: gfucci
  repository: https://github.com/gfucci/skills
  version: "1.3.0"
---

# Laravel PHPUnit Practices

Treat the conventions below as an exhaustive gate. Work is complete when every touched test satisfies every applicable convention.

## Classes and Imports

- Declare every concrete test class `final`. Keep reusable base test classes `abstract`.
- Import the subject under test and every PHPUnit attribute, then use short class names throughout the test, including in `#[CoversClass]`.
- When adding or restructuring a test class, read
  [`references/test-class-structure.md`](references/test-class-structure.md) in full and adapt its illustrative pattern.

## Test Metadata and Names

- Express PHPUnit metadata with native attributes such as `#[Test]`, `#[DataProvider]`, and `#[CoversClass]`.
- Mark every test method with `#[Test]` and use a descriptive camelCase name.
- Keep test method names at 60 characters or fewer while preserving the observable behavior, for example `preventsUserFromStoringProducts`.
- Name new or renamed test methods, helper methods, properties, and constants in English. Preserve established domain terms from production code.

## PHP Issues

- Do not lower `error_reporting` or suppress PHP issue categories to make a test pass. Preserve full reporting with `E_ALL` or `-1` in the
  test bootstrap and PHPUnit configuration.
- Treat every new first-party error, warning, notice, or deprecation reported by PHPUnit as unresolved, even when the process exits successfully.
  Accept an issue only when the test explicitly expects it through a supported PHPUnit API.
- Keep existing issue baselines unchanged unless the task explicitly includes baseline maintenance. Resolve new first-party issues at their source.

## Data Providers

- Use a data provider when its datasets exercise the same observable behavior and keep an identical arrange, act, and assert flow.
- Make each named dataset cover a rule, boundary, equivalence class, or deliberate regression fixture so failures identify the case. Collapse
different literals from the same equivalence class into representative cases for distinct prefixes, boundaries, precedence rules, or other
behavior. Keep fixtures with independent regression value, such as cases from integrations, acceptance testing, or prior bugs, as separate
datasets.
- Declare providers `public static` with an explicit return type.
- Prefer scalar and immutable provider values. Use arrays when the tested contract is itself an array, such as a payload or validation rules.
Instantiate mutable objects and build runtime state in the test. Extract repeated setup, actions, or assertions into private helpers.
- When adding or changing a provider, read
  [`references/data-provider.md`](references/data-provider.md) in full and adapt its illustrative pattern.

## Assertions and Domain Values

- Pass a one-use actual value directly to its assertion when the expression remains readable. Keep a variable when it is reused or names a
non-obvious intermediate state.
- Keep obvious single-use fixture values inline.
- Represent domain states, identifiers, protocol values, configuration keys, and other business concepts with an existing enum, value object,
or public domain constant.
- When no domain type exists, extract a repeated or non-obvious value into a descriptive `private` test constant. Add a constant type when
the project's PHP version supports it.
- When introducing or reviewing test constants and domain values, read
  [`references/domain-values.md`](references/domain-values.md) in full and adapt its illustrative pattern.

## Static and Global State

- Prefer injected collaborators, container bindings, and scoped Laravel or PHPUnit fakes over mutable static properties, singletons, and globals.
- When mutation is unavoidable, capture the exact original value and restore it in `finally` for local mutation or in `tearDown()` or `#[After]`
  for fixture-wide mutation. Restoration must also run when the subject throws or an assertion fails.
- Treat Laravel's teardown as cleanup for framework-owned state only. Explicitly reset application and library static state.
- Use PHPUnit static-property backup only as a scoped fallback when every affected value is serializable and every affected class is loaded
  before the test starts.

## Database Tests

- When a touched test reads or writes a database, read
  [`references/database-testing.md`](references/database-testing.md) in full. Complete the change only after every fixture and isolation gate
  in that reference passes.

## Coverage

- Exercise every changed branch and observable failure path with behavioral assertions.
- If the project has a working coverage command and driver, use them and require at least 90% line coverage for each touched production class. Complete the test change only after the generated report demonstrates the threshold.
- If coverage is not configured, continue without enforcing the numeric threshold and keep the project's dependencies and configuration unchanged.
- If coverage is configured but fails to run, report the failure and leave the coverage gate unresolved.

## Public Contracts and Reflection

- Exercise behavior through the public contract. Treat the need for Reflection to access non-public members as a design signal: simplify the class or extract the behavior into a testable collaborator before writing the test.
- Keep the suite honest. When the required refactor is outside the task scope, report the untested behavior as a blocker and leave this gate unresolved.
