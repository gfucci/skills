# Data Providers

Apply these rules within the touched-test scope in `SKILL.md`. Examples illustrate the conventions; adapt their subjects, limits, and APIs.

## Rules

Choose by data-generation logic. The selection policy and three-argument limit are skill conventions.

| Dataset construction | Attribute and example |
| --- | --- |
| Values without generation logic, regardless of case count | [TestWith](#testwith-no-generation-logic) |
| A short loop or simple transformation | [DataProviderClosure](#dataproviderclosure-simple-logic) |
| Multiple construction steps, interacting combinations, or substantial branching | [DataProvider](#dataprovider-complex-logic) |

- Parameterize only cases with the same observable behavior and arrange, act, and assert flow. Split cases requiring different actions or assertions.
- Keep one dataset per distinct rule, boundary, equivalence class, or regression. Preserve fixtures with independent regression value; remove
  redundant literals. Name each case descriptively: use the second argument of `TestWith` or unique string keys in generated datasets.
- Limit every dataset to three arguments and every parameterized test to three parameters, including expected values and dependency results.
  Match argument order and types to the test signature. Apply this limit to every provider form, including external or repeated attributes.
- Simplify fixtures or split tests that need more arguments. Do not bypass the limit with variadics or by packing unrelated values into an
  array or DTO. Arrays representing the actual input or output contract remain valid single arguments.
- Use `public static` provider methods and `static` provider closures, with explicit return types and an iterable of argument arrays.
  Provider methods must not start with `test` or have `#[Test]`.
- Keep provider data scalar or immutable, with arrays for array contracts. Providers run before `setUpBeforeClass()` and `setUp()`:
  create mutable objects, mocks, services, model factories, and database state in the test or its setup; keep Laravel container and facade calls there.
  Extract repeated runtime setup, actions, or assertions into private helpers.
- Invoke the subject in the test. Define expected results independently of the production implementation.
- Check installed PHP and PHPUnit compatibility when choosing an attribute. Inline closures require PHP 8.5 or later; use a named
  `DataProvider` for simple generation when `DataProviderClosure` is unavailable.

Each example belongs to its own test class with `$this->subject` initialized in setup. Import its attributes from `PHPUnit\Framework\Attributes`.

## TestWith: No Generation Logic

Here, the retry rule accepts zero through three; all cases are literal.

```php
#[Test]
#[TestWith([-1, false], 'below minimum')]
#[TestWith([0, true], 'minimum value')]
#[TestWith([3, true], 'maximum value')]
#[TestWith([4, false], 'above maximum')]
public function validatesRetryLimit(int $attempts, bool $expected): void
{
    $this->assertSame($expected, $this->subject->allowsRetries($attempts));
}
```

## DataProviderClosure: Simple Logic

A short loop builds strings at the name rule's minimum and maximum lengths.

```php
#[Test]
#[DataProviderClosure(static function (): iterable {
    foreach (['minimum length' => 1, 'maximum length' => 80] as $case => $length) {
        yield $case => [str_repeat('a', $length)];
    }
})]
public function acceptsNamesAtLengthBoundaries(string $name): void
{
    $this->assertTrue($this->subject->acceptsName($name));
}
```

## DataProvider: Complex Logic

The provider escapes CSV fields, combines line endings and optional headers, and assembles documents. The reader returns the expected rows.

```php
#[Test]
#[DataProvider('csvRecordsProvider')]
public function parsesCsvRecords(string $csv, bool $hasHeader, array $expectedRows): void
{
    $this->assertSame($expectedRows, $this->subject->parse($csv, $hasHeader));
}

/** @return iterable<string, array{string, bool, list<list<string>>}> */
public static function csvRecordsProvider(): iterable
{
    $expectedRows = [['Ada, "Lima"', "First line\nSecond line"]];
    $fields = [];

    foreach ($expectedRows[0] as $field) {
        $fields[] = '"' . str_replace('"', '""', $field) . '"';
    }

    $record = implode(',', $fields);

    foreach (['LF' => "\n", 'CRLF' => "\r\n"] as $endingName => $lineEnding) {
        foreach ([false, true] as $hasHeader) {
            $header = $hasHeader ? 'name,note' . $lineEnding : '';
            $case = $endingName . ($hasHeader ? ' with header' : ' without header');

            yield $case => [$header . $record . $lineEnding, $hasHeader, $expectedRows];
        }
    }
}
```
