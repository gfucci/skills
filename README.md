# Agent Skills by gfucci

A growing collection of reusable skills for AI agents that support the
[Agent Skills specification](https://agentskills.io).

## Installation

Use the `skills` CLI to choose which skills to install and which supported agents should receive them:

```bash
npx skills@latest add gfucci/skills
```

To install a specific skill directly:

```bash
npx skills@latest add gfucci/skills --skill laravel-phpunit-best-practices
```

Restart your agent or start a new session if the installed skill does not appear immediately.

## Available Skills

| Skill | Description |
| --- | --- |
| [`laravel-phpunit-best-practices`](skills/laravel-phpunit-best-practices/SKILL.md) | PHPUnit 10+ best practices and additional quality gates for Laravel tests. |
| [`bootstrap5ui-best-practices`](skills/bootstrap5ui-best-practices/SKILL.md) | Booststrap 5 UI best practices to build, review and rewrite components. |

## License

Released under the [MIT License](LICENSE).
