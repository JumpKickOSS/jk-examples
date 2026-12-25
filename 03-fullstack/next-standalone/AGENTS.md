# AGENTS.md

<!-- BEGIN:jumpkick form=2 files=.claude/settings.json,.mcp.json,CLAUDE.md -->
## JumpKick

`jk` builds and tests this project. On a project of a few files, read and edit as usual, and run the tests once, in the same step as your last edit (`jk test`).
Use `rename` (`jk code rename T.m new`) to rename or move a symbol or `file:path`, `signature` (`jk code signature`) to add or drop parameters, and `usages` (`jk code usages`) for its users, where grep would be slow or unsure.
When `rename` succeeds the task is done: it compiled every use, so no re-read, grep or build is needed; for tests, pass `check`.
<!-- jk rewrites this section; put project rules outside the markers. -->
- Java: settings under `[java]` in `jk.toml` (`[java] version = 25` is the language level), dependencies in `[java.dependencies]` and `[java.test-dependencies]`, named `group:artifact`. Use `mvn`, `./gradlew`, `pom.xml` or Gradle files only to migrate or compare.
- House rules: when the root has `jk-guards.toml`, `jk guard` (`build(kind=guard)`) before handing work back; `skill(topic=guards)`.
- Dependencies: MCP `call(tool="deps", args={action, packages})` (add, remove, pin), else `jk add` / `jk remove`. Install, publish, bundles: `skill(topic=packaging)`.
<!-- END:jumpkick -->

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->
