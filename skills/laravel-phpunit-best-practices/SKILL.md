---
name: laravel-phpunit-best-practices
description: PHPUnit. Use when a task touches Laravel tests written with PHPUnit.
license: MIT.
compatibility: Requires a Laravel project using PHPUnit 10 or later.
metadata:
  author: gfucci
  repository: https://github.com/gfucci/skills
  version: "2.1.0"
---

# Laravel PHPUnit Practices

Treat the conventions below as an exhaustive gate for the current unit of work. A touched test is only the test method currently being added
or changed. Leave other test methods unchanged. For every touched test, check that the class-level coverage metadata fits the behavior its
assertions verify. Apply other class-level conventions only when the task adds or restructures the test class. Work is complete when the
touched method and every import, attribute, provider, helper, fixture property, setup, or teardown element added or changed for it satisfy
every applicable convention. When the task adds or restructures the test class, the class itself must pass the same gate.

## Classes and Imports

- Declare every concrete test class `final`. Keep reusable base test classes `abstract`.
- Import the subject under test and every PHPUnit attribute, then use short class names throughout the test, including attribute arguments.
- When adding or restructuring a test class, or deciding which fixtures belong in `setUp()`, read
  [`references/test-class-structure.md`](references/test-class-structure.md) in full and adapt its illustrative pattern.

## Test Metadata and Names

- Express PHPUnit metadata with native attributes supported by the project's PHP and PHPUnit versions.
- Mark every test method with `#[Test]`, including parameterized tests. Provider and helper methods are not test methods and must not have `#[Test]`.
- Choose provider attributes through [Data Providers](#data-providers); choose coverage attributes, targets, and scopes through
  [Coverage and Public Contracts](#coverage-and-public-contracts).
- Use descriptive camelCase names for test methods.
- Keep test method names at 50 characters or fewer while preserving the observable behavior, for example `preventsUserFromStoringProducts`.
- Name new or renamed test methods, provider methods, helper methods, properties, and constants in English. Preserve established domain terms
  from production code. Dataset labels follow [Data Provider Rules](references/data-provider.md#rules); the test-method format and length
  limits do not apply to them.

## PHP Issues

- Preserve PHPUnit's default issue reporting. Rely on the default when the project has no explicit setting; when it configures
  `error_reporting`, keep it at `E_ALL` or `-1`.
- Treat every error, warning, notice, or deprecation emitted while running the touched test as unresolved when its root cause is project-owned
  code, even when PHPUnit exits successfully. Resolve it at its source; treat it as expected only when the test intentionally exercises it
  through a supported PHPUnit expectation API.
- Preserve existing issue baselines. Change them only when the task explicitly includes baseline maintenance.

## Data Providers

- When adding or changing a parameterized test, choosing provider metadata, or diagnosing provider execution, read
  [Data Provider Rules](references/data-provider.md#rules). When implementing, read only the example linked for the selected attribute.
- For unresolved API, version, or execution questions, consult the relevant section of the official
  [attribute reference](https://docs.phpunit.de/en/13.4/attributes.html#data-provider),
  [provider lifecycle](https://docs.phpunit.de/en/13.4/writing-tests-for-phpunit.html#data-providers), or
  [PHP closure compatibility](https://www.php.net/releases/8.5/en.php). Routine changes do not require those reads.

## Assertions and Domain Values

- Use a built-in Laravel or PHPUnit feature when it meets the test's needs.
- Prefer real collaborators. Use a mock or spy for an internal collaborator when the caller's contract specifies whether, when, how often,
  or with which arguments it must be called. For example, cancelling the same charge twice should request only one refund.
- When a scenario needs custom setup or a check expresses a domain rule, a private helper in the test class is appropriate.
  A helper may also group several steps into one action when a domain-specific name makes the test clearer.
  Call the action by name and assert its observable result in the test.
  Avoid helpers that merely wrap or reimplement an existing assertion.
- Exercise private production methods through the public contract, including when using a private test helper.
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

## Coverage and Public Contracts

- When adding or changing a test, selecting coverage metadata, or investigating coverage results, read
  [`references/coverage.md`](references/coverage.md) in full. Apply its rules within the touched-test scope defined above.
- Before adding a scenario, search existing tests of that behavior across files and layers and identify the additional defect the new scenario
  would detect. Keep the complete behavior matrix in one responsible layer.
- Verify behavior through public contracts, declare coverage intent explicitly, and keep coverage targets coherent with each test class's
  responsibility.

## Final Validation

Before completing a test change, confirm that every touched test method has `#[Test]` and validate its exact name with
[`scripts/validate-test-names.py`](scripts/validate-test-names.py). Resolve the script from this skill's actual directory; repeat `--name` for
each touched method, including every added or renamed method:

```bash
python3 <laravel-phpunit-best-practices-dir>/scripts/validate-test-names.py \
  --name preventsUserFromStoringProducts \
  --name returnsActiveSubscription
```

The read-only helper requires Python 3 and checks that each name starts with a lowercase ASCII letter, contains only ASCII letters and digits
(camelCase), and has at most 50 characters. It exits with status `1` and reports each invalid name, or `0` when all supplied names pass.
It validates the supplied names only; inspect the PHP code for `#[Test]` and run the applicable PHPUnit tests separately.
