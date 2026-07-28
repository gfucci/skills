---
name: laravel-phpunit-best-practices
description: PHPUnit. Use when a task touches Laravel tests written with PHPUnit. Don't use when a task only touches Pest tests or production PHP without PHPUnit tests.
license: MIT.
compatibility: Requires a Laravel project using PHPUnit 10 or later.
metadata:
  author: gfucci
  repository: https://github.com/gfucci/skills
  version: "2.0.0"
---

# Laravel PHPUnit Practices

Treat the conventions below as an exhaustive gate for the current unit of work. A touched test is only the test method currently being added
or changed; leave other test methods unchanged. Apply class-level conventions only when the task adds or restructures the test class. Work is
complete when the touched method and every import, attribute, provider, helper, fixture property, setup, or teardown element added or changed
for it satisfy every applicable convention. When the task adds or restructures the test class, the class itself must pass the same gate.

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

- Preserve PHPUnit's default issue reporting. Rely on the default when the project has no explicit setting; when it configures
  `error_reporting`, keep it at `E_ALL` or `-1`.
- Treat every error, warning, notice, or deprecation emitted while running the touched test as unresolved when its root cause is project-owned
  code, even when PHPUnit exits successfully. Resolve it at its source; treat it as expected only when the test intentionally exercises it
  through a supported PHPUnit expectation API.
- Preserve existing issue baselines. Change them only when the task explicitly includes baseline maintenance.

## Data Providers

- Use a data provider when its datasets exercise the same observable behavior and keep an identical arrange, act, and assert flow.
- Make each named dataset cover a rule, boundary, equivalence class, or deliberate regression fixture so failures identify the case.
- Collapse literals from the same equivalence class into one representative dataset. Keep separate datasets for distinct prefixes, boundaries,
  precedence rules, or other observable behaviors. Preserve fixtures from integrations, acceptance testing, or prior bugs only when each has
  independent regression value.
- Declare providers `public static` with an explicit return type.
- Prefer scalar and immutable provider values. Use arrays when the tested contract is itself an array, such as a payload or validation rules.
  Instantiate mutable objects and build runtime state in the test. Extract repeated setup, actions, or assertions into private helpers.
- When adding or changing a provider, read
  [`references/data-provider.md`](references/data-provider.md) in full and adapt its illustrative pattern.

## Assertions and Domain Values

- Pass a one-use actual value directly to its assertion when the expression remains readable. Keep a variable when it is reused or names a
  non-obvious intermediate state.
- Apply this precedence to fixture and expected values:
  1. Reuse an existing enum, value object, or public domain constant for a domain state, identifier, protocol value, configuration key, or other
     business concept.
  2. Otherwise, keep an obvious one-use value inline.
  3. Otherwise, extract a repeated or non-obvious value into a descriptive `private` test constant. Add a constant type when the project's PHP
     version supports it.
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

- Exercise every conditional outcome and observable failure path in the subject class with behavioral assertions.
- If the project has a working coverage command and driver, use them and require at least 90% line coverage for the subject class. Complete the
  test change only after the generated report demonstrates the threshold.
- If coverage is not configured, continue without enforcing the numeric threshold and keep the project's dependencies and configuration unchanged.
- If coverage is configured but fails to run, report the failure and leave the coverage gate unresolved.

## Public Contracts and Reflection

- Exercise behavior through the public contract. Treat the need for Reflection to access non-public members as a design signal: simplify the class or extract the behavior into a testable collaborator before writing the test.
- When the required refactor is outside the task scope, report the untested behavior as a blocker and leave this gate unresolved.
