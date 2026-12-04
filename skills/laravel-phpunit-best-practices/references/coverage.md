# Coverage and Public Contracts

Use this reference to reuse existing behavioral coverage, choose coverage metadata, exercise non-public behavior, and keep test classes focused.

## Reuse Existing Coverage

- Inspect existing assertions and datasets for the behavior, including tests in other files and layers. Test names and coverage percentages
  alone do not establish which defects those tests detect.
- Reuse existing coverage when the proposed scenario would detect no additional defect. When it adds a missing case for an already tested
  behavior, prefer extending the existing test or provider when its contract and arrange, act, and assert flow still fit.
- Assign the complete matrix of rule cases, boundaries, and equivalence classes to one layer responsible for the behavior's public contract.
  Higher-level tests may verify integration, authorization, and actual application of the rule with representative cases. Add cases there
  when they detect distinct defects in those responsibilities; avoid repeating the full matrix across layers.

For example, keep the full retry-limit boundary matrix in the tests for the service that owns the rule. Controller tests can verify that
unauthorized callers are rejected and that the route enforces the limit, catching a bypass of the service without replaying every boundary.

## Coverage Intent

Choose metadata from the behavior the assertions intend to verify, before interpreting the coverage report.
If the touched test fits the class's responsibility, correct only missing or inaccurate coverage metadata relevant to that test.
Preserve the coverage intent of existing tests. Place a test for a different responsibility in a test class that owns that behavior.

| Attribute | Scope | Rule |
| --- | --- | --- |
| `#[CoversClass(Subject::class)]` | Test class | Declare the class whose behavior the tests intend to verify. Executing a collaborator does not automatically make it a coverage target. |
| `#[CoversClassesThatImplementInterface(Contract::class)]` | Test class | Target implementations of the interface. |
| `#[CoversClassesThatExtendClass(BaseSubject::class)]` | Test class | Target subclasses of the parent class. |
| `#[CoversTrait(SubjectBehavior::class)]` | Test class | Target the trait. |
| `#[CoversMethod(Subject::class, 'execute')]` | Test class | Target the named production method. |
| `#[CoversFunction('calculateTotal')]` | Test class | Target the function. |
| `#[CoversNamespace('App\Services')]` | Test class | Target code in the namespace. |
| `#[CoversFile(__DIR__ . '/../../app/Services/Subject.php')]` | Test class | Target the source file. |
| `#[CoversDirectory(__DIR__ . '/../../app/Services')]` | Test class | Target directory files, excluding subdirectories. |
| `#[CoversDirectoryRecursively(__DIR__ . '/../../app/Services')]` | Test class | Target directory files, including subdirectories. |
| `#[CoversNothing]` | Test class or test method | Use only for a deliberate decision that these tests must not contribute to coverage. A report showing zero coverage does not justify this attribute. |
| `#[UsesClass(Collaborator::class)]` | Test class | Declare a collaborator that may execute without being a coverage target when needed for strict coverage metadata checks. |
| `#[UsesClassesThatImplementInterface(Contract::class)]` | Test class | Allow interface implementations without covering them. |
| `#[UsesClassesThatExtendClass(BaseCollaborator::class)]` | Test class | Allow subclasses without covering them. |
| `#[UsesTrait(CollaboratorBehavior::class)]` | Test class | Allow the trait without covering it. |
| `#[UsesMethod(Collaborator::class, 'execute')]` | Test class | Allow the production method without covering it. |
| `#[UsesFunction('formatTotal')]` | Test class | Allow the function without covering it. |
| `#[UsesNamespace('App\Support')]` | Test class | Allow namespace code without covering it. |
| `#[UsesFile(__DIR__ . '/../../app/Support/Collaborator.php')]` | Test class | Allow file execution without covering it. |
| `#[UsesDirectory(__DIR__ . '/../../app/Support')]` | Test class | Allow directory files without coverage; excludes subdirectories. |
| `#[UsesDirectoryRecursively(__DIR__ . '/../../app/Support')]` | Test class | Allow directory files without coverage; includes subdirectories. |

These scopes and meanings follow PHPUnit 13.4's
[coverage attributes](https://docs.phpunit.de/en/13.4/attributes.html#code-coverage). Use only attributes supported by the project's installed
PHPUnit version. Adapt example names and paths to the project.

File and directory attributes require paths included in the configured `<source>`; otherwise PHPUnit warns and ignores the attribute.
The `Uses*` attributes allow collaborator execution without making it a coverage target when strict coverage metadata checks require it.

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

- Verify each changed behavior through its public contract, including relevant boundaries and failure cases. Reuse existing tests when their
  assertions already verify the expected outcome. Add or extend a scenario only when it would catch a regression the suite would miss.
- When coverage is available, use the relevant suite's report to find unexecuted lines in the changed code. Check which tests ran before
  treating an uncovered line in a filtered report as a gap in the suite.
- Reserve full coverage of a class for tasks that explicitly request it. Apply any threshold specified by the project or task at its stated
  scope. If coverage collection fails, report the cause and identify any required measurement that remains unverified.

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
