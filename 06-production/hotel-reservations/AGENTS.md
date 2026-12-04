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

## This project

Kestrel & Vine Hotels: a Spring Boot 4 + Angular 22 workspace. Read `README.md` once for the shape.

### Where things go

- `backend/contract` — HTTP DTOs (records + Bean Validation). Nothing else.
- `backend/core` — domain rules in plain Java. No Spring, jOOQ or Jakarta (`core-is-plain-java`).
- `backend/service` — services behind interfaces in `dev.jkexamples.hotel.service`, implementations
  and jOOQ queries in `…service.internal`, migrations in `src/main/resources/db/migration`, seed in
  `db/seed`. MapStruct mappers map domain → DTO here.
- `backend/rest` — controllers over the service interfaces, security, `ApiErrors`. A controller
  returns contract types only (`dto-only-over-http`).
- `frontend` — Angular. API calls in `src/app/api/hotel-api.ts`; types in `models.ts` mirror
  `backend/contract` one for one — change both together.

### Rules

- Every Java package has a `package-info.java` with `@NullMarked`. NullAway failures are errors: fix
  the nullness, do not suppress.
- Schema changes are a new `V<n>__*.sql` in `db/migration`, never an edit to an applied one. jOOQ
  regenerates on the next build. PostgreSQL-only DDL goes between `/* [jooq ignore start] */` and
  `/* [jooq ignore stop] */`; indexed strings are `varchar(n)`.
- Money is minor units (`Money`, `MoneyView`); dates are ISO `LocalDate`s; never floats.
- Put a test in the cheapest tier that can fail for your reason: `src/test` (no Docker),
  `src/integration` (Testcontainers), `src/e2e` (Playwright). Run that tier, then `jk guard`.
- Do not add Lombok, a second logging facade, or a floating version.

### Fast answers

- `jk code query "where is the weekend uplift applied"` before grep; `jk code read Type.method`
  before opening a file; `jk guard explain` for the rules `jk-guards.toml` enforces.
- `jk test --class <fqcn>` for one class; `jk test -f` for the tests an edit touches.
- Demo staff: `desk` / `kestrel-desk`.
