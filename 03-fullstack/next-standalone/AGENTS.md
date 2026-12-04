# AGENTS.md

<!-- BEGIN:jumpkick -->
## JumpKick

**JumpKick** (`jk`) builds, tests and indexes this project: `jk` MCP tools first, the CLI as fallback.
JumpKick rewrites this section; put project rules outside the markers.

| To | MCP | CLI |
|---|---|---|
| test, fix what the verdict names, rerun | `build()` | `jk test -a` |
| some tests / one suite | `build(tests=[T])` / `build(suites=[s])` | `-S T` / `-s s` |
| build | `build(kind=build)` | `jk -a build` |
| every error of the last run | `diagnostics()` | `jk results -A` |
| who uses `T.m`, `T.f`, `T`, `env:NAME` / rename it | `usages` / `rename` | `jk code usages` |
| anything else | `skill(topic=…)` | `jk skill <topic>` |

- Done when `build()` is OK, or when `rename` says the task is done (it ran the tests).
  `· up to date`: nothing was left to run. A `W` saying an input moved: rerun.
- A complete `usages` answer is final: do not grep, re-read or re-test to check it.
- Java: settings under `[java]` in `jk.toml` (`[java] version = 25` is the language level), dependencies in `[java.dependencies]` and `[java.test-dependencies]`, named `group:artifact`. Never add `pom.xml` or Gradle files, or run `mvn` or `./gradlew`.
- House rules: when the root has `jk-guards.toml`, `jk guard` (`build(kind=guard)`) before handing work back; `skill(topic=guards)`.
- Dependencies: MCP `call(tool="deps", args={action, packages})` (add, remove, pin), else `jk add` / `jk remove`. Install, publish, bundles: `skill(topic=packaging)`.
<!-- END:jumpkick -->

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->
