# Test Class Structure

Use this pattern when adding or restructuring a test class. Adapt the subject, names, setup, and assertion to the behavior under test.

```php
use App\Services\CompanyService;
use PHPUnit\Framework\Attributes\CoversClass;
use PHPUnit\Framework\Attributes\Test;
use Tests\TestCase;

#[CoversClass(CompanyService::class)]
final class CompanyServiceTest extends TestCase
{
    private CompanyService $subject;

    protected function setUp(): void
    {
        parent::setUp();

        $this->subject = new CompanyService();
    }

    #[Test]
    public function returnsFooAndBar(): void
    {
        $this->assertSame('foo', $this->subject->foo());
        $this->assertSame('bar', $this->subject->bar());
    }

    #[Test]
    public function returnsFizzBuzz(): void
    {
        $this->assertSame(
            ['fizz', 'buzz'],
            $this->subject->fizzBuzz(),
        );
    }
}
```
