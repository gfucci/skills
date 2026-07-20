---
name: laravel-phpunit-best-practices
description: PHPUnit. Use when a task touches Laravel tests written with PHPUnit. Don't use when a task only touches Pest tests or production PHP without PHPUnit tests.
license: MIT. See LICENSE.txt for full terms
compatibility: Requires a Laravel project using PHPUnit 10 or later.
metadata:
  author: gfucci
  repository: https://github.com/gfucci/skills
  version: "1.1.0"
---

# Laravel PHPUnit Practices

Treat the conventions below as an exhaustive gate. Work is complete when every touched test satisfies every applicable convention.

## Optional Laravel Boost Guidance

Before changing or reviewing a Laravel test, check whether the `laravel-best-practices` skill is available.

- If available, resolve `rules/testing.md` from that skill's directory and read it in full. Use it as the baseline for Laravel-specific
testing behavior. Apply this skill's complementary PHPUnit practices and additional quality gates, including data-provider design,
assertions, coverage, public-contract testing, and Reflection constraints. Resolve conflicts in favor of repository instructions, then
Laravel Boost for Laravel-specific behavior.
- If unavailable, continue using this skill alone and keep the project's dependencies unchanged.

## Classes and Imports

- Declare every concrete test class `final`. Keep reusable base test classes `abstract`.
- Import the subject under test and every PHPUnit attribute, then use short class names throughout the test, including in `#[CoversClass]`.

```php
use App\Http\Requests\CompanyRequest;
use PHPUnit\Framework\Attributes\CoversClass;
use PHPUnit\Framework\Attributes\Test;
use Tests\TestCase;

#[CoversClass(CompanyRequest::class)]
final class CompanyRequestTest extends TestCase
{
    private CompanyRequest $subject;

    protected function setUp(): void
    {
        parent::setUp();

        $this->subject = new CompanyRequest();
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
- Mark every test method with `#[Test]` and use a descriptive camelCase name.
- Keep test method names at 100 characters or fewer while preserving the observable behavior, for example `preventsUserFromStoringProducts`.
- Name new or renamed test methods, helper methods, properties, and constants in English. Preserve established domain terms from production code.

## Data Providers

- Use a data provider when its datasets exercise the same observable behavior and keep an identical arrange, act, and assert flow.
- Make each named dataset cover a rule, boundary, equivalence class, or deliberate regression fixture so failures identify the case. Collapse
different literals from the same equivalence class into representative cases for distinct prefixes, boundaries, precedence rules, or other
behavior. Keep fixtures with independent regression value, such as cases from integrations, acceptance testing, or prior bugs, as separate
datasets.
- Declare providers `public static` with an explicit return type.
- Prefer scalar and immutable provider values. Use arrays when the tested contract is itself an array, such as a payload or validation rules.
Instantiate mutable objects and build runtime state in the test. Extract repeated setup, actions, or assertions into private helpers.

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


## Assertions and Domain Values

- Pass a one-use actual value directly to its assertion when the expression remains readable. Keep a variable when it is reused or names a
non-obvious intermediate state.
- Keep obvious single-use fixture values inline.
- Represent domain states, identifiers, protocol values, configuration keys, and other business concepts with an existing enum, value object,
or public domain constant.
- When no domain type exists, extract a repeated or non-obvious value into a descriptive `private` test constant. Add a constant type when
the project's PHP version supports it.

```php
private const SUBSCRIPTION_ID = 123;

#[Test]
public function returnsActiveSubscription(): void
{
    $this->assertSame([
        'subscription_id' => self::SUBSCRIPTION_ID,
        'status' => SubscriptionStatus::ACTIVE,
    ], $this->subject->attributes());
}
```

## Coverage

- Exercise every changed branch and observable failure path with behavioral assertions.
- If the project has a working coverage command and driver, use them and require at least 90% line coverage for each touched production class. Complete the test change only after the generated report demonstrates the threshold.
- If coverage is not configured, continue without enforcing the numeric threshold and keep the project's dependencies and configuration unchanged.
- If coverage is configured but fails to run, report the failure and leave the coverage gate unresolved.

## Public Contracts and Reflection

- Exercise behavior through the public contract. Treat the need for Reflection to access non-public members as a design signal: simplify the class or extract the behavior into a testable collaborator before writing the test.
- Keep the suite honest. When the required refactor is outside the task scope, report the untested behavior as a blocker and leave this gate unresolved.
