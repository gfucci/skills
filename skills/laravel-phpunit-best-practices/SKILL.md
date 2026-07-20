---
name: laravel-phpunit-best-practices
description: PHPUnit. Use when a task touches Laravel Feature, Unit, integration, or mocking test code. Don't use for Pest tests or production PHP code.
---

# Laravel PHPUnit Style

Read [Laravel testing best practices](../laravel-best-practices/rules/testing.md) in full before changing or reviewing a Laravel test. That reference owns Laravel testing behavior; this skill owns PHPUnit syntax and test-code shape.

Treat the conventions below as an exhaustive gate. Work is complete when every touched test satisfies every applicable convention.

## Classes and Imports

- Declare every concrete test class `final`. Keep reusable base test classes `abstract`.
- Import the subject under test and every PHPUnit attribute, then use short class names throughout the test, including in `#[CoversClass]`.

```php
use App\Http\Requests\EmpresaRequest;
use PHPUnit\Framework\Attributes\CoversClass;
use PHPUnit\Framework\Attributes\Test;
use Tests\TestCase;

#[CoversClass(EmpresaRequest::class)]
final class EmpresaRequestTest extends TestCase
{
    private EmpresaRequest $subject;

    protected function setUp(): void
    {
        parent::setUp();

        $this->subject = new EmpresaRequest();
    }

    #[Test]
    public function returnsAttributes(): void
    {
        $this->assertSame([], $this->subject->attributes());
    }
}
```

## Test Metadata and Names

- Express PHPUnit metadata with native attributes such as `#[Test]`, `#[DataProvider]`, and `#[CoversClass]`.
- Mark every test method with `#[Test]`.
- Name test methods in descriptive camelCase without the `test_` prefix.
- Keep test method names at 100 characters or fewer while preserving the observable behavior, for example `preventsUserFromStoringProducts`
- Name new or renamed test methods, helper methods, properties, and constants in English. Preserve established domain terms from production code.

## Data Providers

- Use a data provider when each dataset represents a meaningful variation of the same observable behavior and the arrange, act, and assert flow
remains identical.
- Declare providers `public static` with an explicit return type.
- Use named datasets so a failed case identifies itself.
- Keep providers limited to scalar values, immutable value objects, or test stubs. Build runtime state in the test and extract repeated setup,
actions, or assertions into private helpers.

```php
#[Test]
#[DataProvider('tokensProvider')]
public function returnsToken(string $environment, string $expectedToken): void
{
    $this->assertSame($expectedToken, $this->subject->tokenFor($environment));
}

/** @return array<string, array{string, string}> */
public static function tokensProvider(): array
{
    return [
        'local environment' => ['local', 'token_local'],
        'production environment' => ['production', 'token_production'],
        'testing environment' => ['testing', 'token_testing'],
    ];
}
```

## Assertions and Shared Values

- Pass a one-use actual value directly to its assertion when the expression remains readable. Keep a variable when it is reused or names a non-obvious intermediate state.
- Extract values repeated across tests into descriptive, typed `private` constants. Keep single-use literals inline.

```php
private const int SUBSCRIPTION_ID = 123;

#[Test]
public function returnsAttributes(): void
{
    $this->assertSame([
        'subscription_id' => self::SUBSCRIPTION_ID,
    ], $this->subject->attributes());
}
```

## Coverage

- Require at least 90% line coverage for each production class under test that is touched by the task, measured in a generated coverage report.
- Exercise every changed branch and observable failure path. Treat line coverage as a floor, not a substitute for behavioral assertions.
- Complete the test change only after the coverage report demonstrates the required threshold.

## Public Contracts and Reflection

- Exercise behavior through the public contract. Treat the need for Reflection to access non-public members as a design signal: simplify the
class or extract the behavior into a testable collaborator before writing the test.
- Keep the suite honest. Report the untested behavior as a blocker when the required refactor is outside the task scope; a skipped or
incomplete test does not satisfy this gate.
