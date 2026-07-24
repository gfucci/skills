# Data Provider

Use this as an illustrative pattern. Adapt the provider name, datasets, types, and assertion to the behavior under test.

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
