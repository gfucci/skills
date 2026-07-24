# Domain Values

Use this as an illustrative fallback pattern. Adapt the test constant and assertion to the behavior under test.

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
