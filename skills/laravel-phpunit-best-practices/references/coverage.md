# Coverage and Public Contracts

Use this reference to choose coverage metadata, exercise non-public behavior, and keep test classes focused. Apply class-level changes only
when adding or restructuring a test class, as defined in `SKILL.md`.

## Coverage Intent

Choose metadata from the behavior the assertions intend to verify, before interpreting the coverage report.

| Attribute | Scope | Rule |
| --- | --- | --- |
| `#[CoversClass(Subject::class)]` | Test class | Declare the class whose behavior the tests intend to verify. Executing a collaborator does not automatically make it a coverage target. |
| `#[CoversNothing]` | Test class or test method | Use only for a deliberate decision that these tests must not contribute to coverage. A report showing zero coverage does not justify this attribute. |
| `#[UsesClass(Collaborator::class)]` | Test class | Declare a collaborator that may execute without being a coverage target when needed for strict coverage metadata checks. |

These scopes and meanings follow PHPUnit's
[coverage attributes](https://docs.phpunit.de/en/13.4/attributes.html#code-coverage).

- Keep `CoversClass` tied to the intended subject. Do not add collaborators as targets merely to silence strict coverage warnings or increase
  reported coverage; use `UsesClass` when their execution is intentional and their behavior is not the subject of the test.
- Apply `CoversNothing` at the narrowest intended scope. On a method, it suppresses coverage collection only for that test, even when the
  class declares `CoversClass`. On a class, it suppresses collection for every test method in that class. Never exclude the whole test class
  when the decision concerns only one method.
- Keep behavioral assertions in deliberately excluded tests. `CoversNothing` changes their contribution to coverage, not their obligation
  to verify observable behavior.
- Investigate unexpected zero coverage: check the selected tests, the executed public path, metadata, source filters, and report generation.
  Correct the cause without relabeling a test as `CoversNothing` merely to accommodate the result.

## Coverage Verification

- Exercise every conditional outcome and observable failure path in the subject class with behavioral assertions.
- If the project has a working coverage command and driver, use them and require at least 90% line coverage for the subject class. Complete the
  test change only after the generated report demonstrates the threshold.
- If coverage is not configured, continue without enforcing the numeric threshold and keep the project's dependencies and configuration unchanged.
- If coverage is configured but fails to run, report the failure and leave the coverage gate unresolved.

## Non-Public Behavior

- First trace callers, application entry points, and existing tests to find the public path that exercises the behavior and the conditions
  needed to reach it, before considering changes to production code.
- Exercise `private` and `protected` methods through the application's public contract: public methods, HTTP routes, commands, or other
  supported entry points. Assert observable results, state changes, or failures rather than calling internal members directly.
- Do not bypass visibility to access non-public members under test through Reflection, bound closures (`Closure::bind`, `Closure::bindTo`,
  or `Closure::call`), or subclasses created only for that access. These workarounds remain prohibited even when they would raise coverage.
- If no public path can exercise the behavior, explain the limitation. Do not automatically require a production refactor or block the test
  change merely to make an internal detail directly testable. Consider a refactor only when justified by the requested behavior or design work
  and within the task scope.

## Test Class Cohesion

- Prefer one main coverage target per test class. Group tests around that target's public responsibility.
- Separate independent responsibilities into their own test classes with their own coverage targets. Shared fixtures or execution in the
  same request do not make those responsibilities a single subject.
- For example, a controller test may execute a service while asserting the controller's HTTP contract. Keep the controller as its main
  target; test independent service rules in the service's own test class. Declare the service with `UsesClass` only when needed for strict
  coverage checks in the controller test.
