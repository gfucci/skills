# Domain Values

This pattern applies the value precedence from `SKILL.md`: `SubscriptionStatus::ACTIVE` and `Subscription::PRODUCTS` are pre-existing
production representations, `'web'` is an obvious one-use value, and `self::SUBSCRIPTION_ID` is the private fallback for a repeated identifier
without a domain representation. Adapt the values and assertions to the behavior under test.

```php
private const SUBSCRIPTION_ID = 123;

#[Test]
public function returnsActiveSubscription(): void
{
    $this->assertSame([
        'subscription_id' => self::SUBSCRIPTION_ID,
        'status' => SubscriptionStatus::ACTIVE,
        'channel' => 'web',
    ], $this->subject->attributes());
}

#[Test]
public function returnsSubscriptionWithProducts(): void
{
    $this->assertSame([
        'subscription_id' => self::SUBSCRIPTION_ID,
        'products' => Subscription::PRODUCTS,
    ], $this->subject->attributes());
}
```
