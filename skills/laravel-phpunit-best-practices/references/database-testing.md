# Database Testing

## Explicit Fixtures

- Create every behavior-relevant database record explicitly in the test or its setup with model factories or a deliberately invoked seeder.
- Prefer named factory states and sequences over repeated attribute overrides.
- Seed stable reference data deterministically and declare that dependency in the test class or its base class.
- Resolve identifiers from fixtures created by the test instead of hard-coding IDs from a shared snapshot.
- Run database tests against the project's dedicated testing database.

## Isolation

- Apply a database-isolation trait to every test that writes to the database, directly or through its base class.
- Follow the repository's established isolation mechanism. Otherwise, default to `RefreshDatabase` for ordinary Laravel feature tests.
- Use `LazilyRefreshDatabase` when the project supports it and the test class may not touch the database. Use `DatabaseTransactions` when the
  schema is already prepared and every write uses a transacted connection.
- Include every written connection in `$connectionsToTransact`.
- Use `DatabaseTruncation` or `DatabaseMigrations` when transactions cannot span the behavior under test, including browser tests and work
  performed by another process.
- Do not replace database isolation with ad hoc deletes in `tearDown()`. Use Laravel's isolation traits so cleanup also covers records created
  indirectly by the behavior under test.
- Treat a separate database per parallel worker as process isolation; keep per-test isolation in place within every worker.

## Completion Gate

Work is complete only when every database dependency comes from explicit setup and every written connection returns to its pre-test data state,
regardless of test order or parallel execution.
