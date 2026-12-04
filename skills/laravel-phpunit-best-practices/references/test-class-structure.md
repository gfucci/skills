# Test Class Structure

- Keep `setUp()` small. Put configuration there only when every test in the class needs it. It may also construct the subject or a real
  collaborator if every test uses that object and construction is lightweight and performs no I/O.
- Keep scenario-specific inputs and dependencies in the test that uses them. For repeated model fixtures, reuse
  [factories and named states](database-testing.md#explicit-fixtures). For repeated construction steps, call a
  [private helper](../SKILL.md#assertions-and-domain-values) from the tests that need it.
- Exercise one behavior through one public action per test. Multiple assertions can describe different parts of the same observable result.

```php
namespace Tests\Unit;

use App\Enums\Currency;
use App\Services\QuoteCalculator;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\CoversClass;
use PHPUnit\Framework\Attributes\Test;
use Tests\TestCase;

#[CoversClass(QuoteCalculator::class)]
final class QuoteCalculatorTest extends TestCase
{
    private const MINIMUM_QUANTITY = 3;

    private QuoteCalculator $subject;

    protected function setUp(): void
    {
        parent::setUp();

        config(['quotes.minimum_quantity' => self::MINIMUM_QUANTITY]);

        $this->subject = new QuoteCalculator();
    }

    #[Test]
    public function quotesMinimumQuantityInUsd(): void
    {
        $quote = $this->subject->quote(unitPriceInCents: 250, quantity: self::MINIMUM_QUANTITY);

        $this->assertSame(750, $quote->amountInCents);
        $this->assertSame(Currency::USD, $quote->currency);
    }

    #[Test]
    public function rejectsQuantityBelowMinimum(): void
    {
        $this->expectException(InvalidArgumentException::class);

        $this->subject->quote(unitPriceInCents: 100, quantity: self::MINIMUM_QUANTITY - 1);
    }
}
```
