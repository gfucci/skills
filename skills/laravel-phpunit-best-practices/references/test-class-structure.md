# Test Class Structure

Use this as an illustrative pattern. Adapt the subject, names, setup, and assertions to the behavior under test.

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
