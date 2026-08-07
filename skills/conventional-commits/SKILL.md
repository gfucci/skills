---
name: conventional-commits
description: Conventional Commits. Use when a Git commit message is needed in this repository. Don't use for change summaries without a commit.
---

# Conventional Commits

Treat this skill's catalogs as the repository authority for commit types and contexts.

## Workflow

**Step 1: Classify the change**

1. Inspect every change that will enter the commit, including the index after staging is complete.
2. Read `references/commit-types.md` in full before choosing exactly one type for the change's primary intent.
3. Split into coherent commits any changes that cannot be described by one type and one optional context.

*Done when:* Exactly one type and, when applicable, one context describe every change intended for the commit.

**Step 2: Compose the message**

1. Use `<type>: <description>` without a context or `<type>(<context>): <description>` with a context.
2. Keep the type and context lowercase, exactly as they appear in the catalogs.
3. Write all human-language while preserving conventional identifiers exactly.
4. Keep the description concise and objective, ending on its final word.

*Done when:* The header matches one of the two formats, contains an allowed type, uses at most one allowed context, and has a non-empty description.

**Step 3: Validate and finish**

1. Compare the final message with the diff intended for the commit and confirm that it describes the primary intent.
2. When the request includes creating the commit, run `git commit` with the validated message and confirm the header with `git log -1 --format=%s`.
3. When a hook blocks the commit, correct the reported cause and repeat validation before trying again.
4. When the request only asks for composition or validation, return the validated message without creating a commit.

*Done when:* The validated message was returned or the created commit's header matches it exactly.
