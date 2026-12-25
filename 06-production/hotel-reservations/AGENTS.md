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
