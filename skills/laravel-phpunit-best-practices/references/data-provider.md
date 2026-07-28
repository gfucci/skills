# Data Provider

Use this pattern to keep one named dataset per distinct boundary while preserving the same arrange, act, and assert flow. Adapt the provider
name, datasets, types, and assertion to the behavior under test.

```php
#[Test]
#[DataProvider('retryLimitProvider')]
public function validatesRetryLimit(int $attempts, bool $expected): void
{
    $this->assertSame($expected, $this->subject->allowsRetries($attempts));
}

/** @return array<string, array{int, bool}> */
public static function retryLimitProvider(): array
{
    return [
        'below minimum' => [-1, false],
        'minimum value' => [0, true],
        'maximum value' => [3, true],
        'above maximum' => [4, false],
    ];
}
```
