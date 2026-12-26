# jk-examples

**Examples of how to use [JumpKick](https://github.com/JumpKickOSS/jk) (`jk`) well, and the black-box
suite that holds the tool to them.**

Each directory is a self-contained JumpKick project (or an orchestrated third-party checkout) that
exercises a real slice of the tool against real repositories and toolchains. They exist to:

1. **Teach** idiomatic `jk.toml`, workspaces, plugins, guards, test tiers and layout conventions
2. **Validate** ongoing product changes end-to-end (lock, resolve, compile, test, package, run)
3. **Benchmark** cold / warm / incremental builds as the engine evolves

Sibling product repo: [JumpKickOSS/jk](https://github.com/JumpKickOSS/jk). Scenarios track that
repo's `main` closely; build them with a current `jk`.

## Layout

The numbered directories are a learning path: start at `01-start/` and stop when you have what you
need. `ports/` and `bench/` are validation and measurement, not teaching material.

| Dir | What's there |
|---|---|
| `01-start/` | One small project per language: the first thing to read. |
| `02-services/` | Backend services on a framework (Spring Boot, Micronaut, Ktor, Netty). |
| `03-fullstack/` | A JVM or Go backend beside a front end jk builds as a node module, or the front end alone. |
| `04-clients/` | Apps people run on a device or a desktop: Android, JavaFX. |
| `05-recipes/` | One jk feature per project: codegen, lint, test tiers, packaging, build logic, migration, supply chain. |
| `06-production/` | Production-shaped applications that use everything together. |
| `ports/` | Third-party builds ported to jk via a pinned checkout plus an `overlay/` (`setup.sh`). |
| `bench/` | Benchmark harnesses that run jk against real repositories outside this tree. |

## Scenarios

### 01-start — one per language

| Dir | Language | Shows |
|---|---|---|
| `01-start/java-cli/` | Java | A plain CLI with no framework or plugin, plus core JVM AOT (`jk build --aot-cache`). |
| `01-start/java-library/` | Java | A library packaged for release: sources and javadoc jars, a Central-ready POM from `[publish]`, `git.properties`, CycloneDX and SPDX SBOMs, JSpecify. |
| `01-start/java-workspace/` | Java | A framework-free three-module workspace: identity and versions declared once, `[java.export-dependencies]` vs `[java.dependencies]`, a contract test shared with `kind = "tests"`, `-m`, `--affected`. |
| `01-start/kotlin-cli/` | Kotlin | Project-declared Kotlin compiler plugins (`[[java.kotlin-plugins]]`) via kotlinx-serialization. |
| `01-start/kotlin-library/` | Kotlin | The `library` template as `jk new` writes it: a sources jar beside the jar (`[java.dokka]` asks for a Dokka javadoc jar, not built by JumpKick 0.74), `git.properties` from `[java.build-info]`, the `library` guard pack, exact pins. |
| `01-start/groovy-cli/` | Groovy + Java | Groovy and Java compiled jointly in one module (each calls the other), `CliBuilder`, Spock specs with a data table. |
| `01-start/java-scala-mixed/` | Java + Scala | **A mixed Java/Scala module through jk's BSP**: one Zinc session for both halves referencing each other, one `scala` build target Metals imports (compiler version and jars, `scalacOptions` / `javacOptions`), `buildTarget/compile` with a Scala diagnostic — the wire recorded by `bsp-session.py`. |

### 02-services — backends on a framework

| Dir | Language | Shows |
|---|---|---|
| `02-services/spring-boot-kitchen-sink/` | Java | Spring Boot at an exact pin — web + data-jpa + validation + actuator, BOM auto-import, boot-jar layout, `aot = true` (Spring's AOT step, run by `jk native`), `[java.build-info]`, the actuator `sbom` endpoint over jk's SBOM, dev-scope devtools, `[java.image]`. |
| `02-services/spring-boot-petshop/` | Java | Multi-module Spring Boot pet shop (domain / service / web) — Boot's BOM as the workspace platform, workspace DI + MockMvc tests, the spring and monorepo guard packs. |
| `02-services/micronaut-http/` | Java | Micronaut HTTP service — the `[java.micronaut]` plugin at an exact platform pin, assembly fat jar, `@MicronautTest` client smoke, `[java.native]` through `jk native`, `[java.image]`. |
| `02-services/quarkus-rest/` | Java | Quarkus REST + Hibernate ORM Panache + Flyway on PostgreSQL 18 — `[java.quarkus] version` and versionless extensions, the augment and `@QuarkusTest` models from the lock, plain JUnit in `src/test` and Dev Services Postgres in `src/integration`, the fast-jar `[java.image]`. |
| `02-services/spring-boot-jpa-enhanced/` | Java | `[java.hibernate] enhance`: build-time bytecode enhancement from the project's own Hibernate — a lazily loaded `@Lob`, self-tracking dirtiness, association management — each proved by a `@DataJpaTest`. |
| `02-services/grails-app/` | Groovy | A Grails 8 guestbook (Spring Boot 4): GORM domain and validation, a controller and a GSP page, Spock `DomainUnitTest` / `ControllerUnitTest`, all from one `jk.toml` with `[java.grails] version`. |
| `02-services/ktor-petshop/` | Kotlin | Multi-module Ktor + **Koin** + **Exposed** + H2 pet shop — Kotlin workspace dogfood; the `domain` library's sources jar (its Dokka javadoc jar is not built by JumpKick 0.74) and `[java.build-info]`. |
| `02-services/netty-echo/` | Java | Small Netty echo server on the published `netty-all` (4.2 `MultiThreadIoEventLoopGroup`), an `EmbeddedChannel` handler test and `[java.image]` — lightweight harness seed. |

### 03-fullstack — a backend and a front end

| Dir | Shows |
|---|---|
| `03-fullstack/spring-boot-spa/` | **A JVM backend serving a single-page front end**: a `web` node module jk builds on the locked Node.js and puts on the app's classpath under `static/`, the app serving `classpath:/static/` with an SPA fallback; `jk dev` serves the bundle from the app's build (JumpKick 0.74 does not infer the Vite dev server yet). |
| `03-fullstack/vite-react/` | A Boot app serving a Vite + React SPA from its image: `jk new -t …/webapp --frontend vite-react`, the SPA a node module whose bundle the Boot jar carries under `static/`. |
| `03-fullstack/two-frontends/` | One Boot API, a Vite admin SPA and a Next storefront that both call it (Vite's proxy, a Next `rewrites()`); `jk dev -m app` runs the API serving the admin bundle (JumpKick 0.74 runs one program per session and infers no front-end dev server). |
| `03-fullstack/vite-sidecar/` | `[java.node] dir = "web"`: a Vite front end as a node build of the JVM module, its bundle in the jar under `static/`, and `[dev] ready` gating `jk dev`'s front door. |
| `03-fullstack/go-frontends/` | **A Go server and two front ends**: a Vite SPA embedded in the program and a SvelteKit server that calls it; one `jk image` for all, the SPA inside the Go image or on nginx. |
| `03-fullstack/angular/` | An Angular SPA as a node module: `ng build` and `ng test` (Vitest) as jk steps, inferred from `angular.json`; `jk image` ships it on nginx. |
| `03-fullstack/next-standalone/` | A Next.js standalone server as a node module: `jk build`, `jk run`, a distroless Node.js image. |
| `03-fullstack/sveltekit-node/` | SvelteKit on adapter-node: a Node.js server `jk run` starts and `jk image` ships. |

### 04-clients — Android and desktop

| Dir | Shows |
|---|---|
| `04-clients/hello-compose/` | **The small-app path**: the `android/compose` template grown to one screen with a `ViewModel`, JUnit 5 on the logic, a Robolectric Compose UI test on the JVM, and a debug APK in about a minute. |
| `04-clients/javafx-desktop/` | A JavaFX loan calculator: FXML, a controller, the arithmetic tested without a display, and `[java.javafx]` putting OpenJFX on the module path for `jk run`. |
| `04-clients/nowinandroid/` | **The Android north star**: Google's reference app, all 27 modules — Compose, Hilt (unmodified sources), Room auto-migrations, protobuf/datastore, kotlinx-serialization, navigation3, a contentType variant dimension, non-transitive R, demo-debug APK + signed R8 release AAB. No Gradle, no AGP. A pinned checkout plus `overlay/`. |

### 05-recipes — one feature each

| Dir | Shows |
|---|---|
| `05-recipes/codegen/antlr/` | The `[java.antlr]` preset: an expression language from one grammar — lexer, parser and visitor generated in the package the grammar's directory names, the runtime pinned to the tool's version. |
| `05-recipes/codegen/openapi/` | The `[java.openapi]` preset beside `[java.spring-boot]`: a Spring interface generated from `api/openapi.yaml`, implemented by a Boot controller; a spec edit regenerates. |
| `05-recipes/codegen/avro/` | The `[java.avro]` preset: Avro schemas compiled in the generate stage, the classes joining the compile, `string-type`, `[java.avro] version` written beside the runtime pin so `jk update` moves both. |
| `05-recipes/codegen/jaxb/` | The `[java.jaxb]` preset: xjc over `src/main/xsd` into one package, the `jakarta.xml.bind` API and the JAXB runtime as the only dependencies, `[java.jaxb] version` on the runtime's line. |
| `05-recipes/codegen/jooq/` | The `[java.jooq]` preset over DDL scripts: the Flyway migrations applied in memory through `DDLDatabase`, typed tables and references generated, no database for the build. |
| `05-recipes/codegen/protobuf/` | The protobuf plugin: provisioned per-OS protoc, Java + Kotlin DSL (lite) codegen. |
| `05-recipes/codegen/graphql/` | GraphQL codegen as a `[java.generate]` recipe: DGS codegen's command line over the schema, typed types + client joining the compile, the tool closure fetched and cached. |
| `05-recipes/lint/checkstyle/` | `[java.lint] checkstyle` as a cached step after compile: findings as diagnostics with the rule id, `fail-on`, a rule set that repeats nothing `jk format` owns. |
| `05-recipes/lint/all-tools/` | The four-tool `[java.lint]` table — Checkstyle, a project PMD ruleset, SpotBugs over the classes, detekt over Kotlin — each its own cached step; runs the real tools so their report parsers see real output. |
| `05-recipes/build-logic/line-count/` | Project build logic in `.jk/scripts/`: a Groovy stem script at the `after-resources` anchor counts the source lines and hands the result to the app as a resource. |
| `05-recipes/test/testng/` | TestNG through the JUnit team's engine: `org.testng:testng` declared, the engine injected by `jk lock`, a `@DataProvider` fanned out, a TestNG group as a Platform tag in the tier table. |
| `05-recipes/test/migrations/` | Flyway and Liquibase over one module's scripts: the unit tier on H2, the integration tier on a PostgreSQL Testcontainer, `jk run` migrating an H2 file, and both tools as pinned `jk tool install` / `jk tool run` commands. |
| `05-recipes/plugins/intellij-plugin/` | `[java.intellij]`: an IntelliJ IDEA action compiled against the platform modules `libraries` names, `BasePlatformTestCase` tests in a headless IDE, and the zip an IDE installs from disk. |
| `05-recipes/plugins/jk-plugin/` | Writing a jk plugin against the published SDK (a manifest plus a code layer with one step) and a consumer that pins the jar by SHA-256, trusts it and builds with its `[java.hello]` table. |
| `05-recipes/supply-chain/` | Supply-chain controls as build steps: exact pins and a checksummed lock, `[java.deny.sources]`, `jk audit` against OSV with a reviewed `[audit] ignore` that expires, a guard keeping the excepted library test-only, SBOMs in the jar and from `jk publish -S`. |
| `05-recipes/migrate/from-maven/` | `jk import pom.xml`: a typical POM (properties, an imported BOM, scopes, a jar manifest) beside the `jk.toml` it becomes, committed unedited; `jk mvn verify` and `jk build` on one tree; a re-import check that the import is reproducible. |
| `05-recipes/migrate/from-gradle/` | `jk import settings.gradle.kts`: a two-project Kotlin DSL build with a version catalog, a platform, `api`/`implementation`, `application` and a toolchain, evaluated by Gradle in a fork; `jk gradle build` and `jk build` on one tree; the same re-import check. |
| `05-recipes/packaging/assembly/` | `[java.application] assembly = true`: a runnable fat jar beside the thin one, merged service files, `java -jar`. |
| `05-recipes/packaging/native-cli/` | `jk native`: a picocli checksum tool as one GraalVM executable, its reflection config generated by picocli's annotation processor; `[java.native] enabled = true` leaves `jk build` a JVM build. |
| `05-recipes/packaging/shrink/` | The minified jar: R8 `--classfile` full mode collapsing a fat jar. |
| `05-recipes/packaging/variants/` | `[java.variants]`: a custom dimension on a plain JVM app — per-value `extra-src` + deps, union lockfile, a default value and an explicit selection. |
| `05-recipes/packaging/profiles-vs-variants/` | The decision matrix as running code: a profile (how), a feature (what capability), and the build-type variant (which product) side by side. |

### 06-production — everything together

| Dir | Shows |
|---|---|
| `06-production/hotel-reservations/` | **Kestrel & Vine Hotels**: Spring Boot 4 in four modules (contract, core, service, rest) + Angular 22 with Material 3; PostgreSQL 18 with an exclusion constraint, Flyway migrations and seed, jOOQ generated from the migrations, MapStruct, JSpecify + NullAway, ArchUnit and project guard rules, unit / Testcontainers / Playwright tiers, `jk dev` with a database sidecar, an OCI image with a trained AOT cache, `AGENTS.md` and `jk code` queries. |

### ports and bench

| Dir | Shows |
|---|---|
| `ports/netty/` | **Full Netty Maven→jk port** (~40 modules, Mill graph parity) — black-box + benchmarks. A pinned checkout plus `overlay/`. |
| `bench/agent-graph/` | Tokens an agent reads before it finds the answer to ten navigation questions about the hotel app: grep-and-open vs graphify vs `jk code`; `RESULTS.md` is a ratchet. |
| `bench/maven-top20/` | The 20 most-starred Maven-built repositories, each pinned to a SHA and driven through its own Maven build and `jk import` → `lock` → `build` → `test`; `RESULTS.md` is a ratchet. |

One scenario per directory; keep each self-contained and its README honest about deviations. A
new scenario goes in the first directory whose description fits it.

The root `jk.toml` only groups the scenarios (`[workspaces] members`): `jk build` at the root builds
each one in turn, exactly as `jk build` inside it does, and contributes nothing a scenario reads.
`04-clients/hello-compose` (it downloads the Android SDK, whose licence must be accepted) and
`05-recipes/plugins/jk-plugin/consumer` (it loads a plugin `jk trust plugin` must approve first)
are left out with their reasons; `jk build -p all` adds them back. The pinned checkouts and the
benchmarks are not members.

## Conventions every scenario follows

- **jk's `jk.toml` format** (`docs/manifest.md` in the jk repository). `name` and `version` sit at
  the top of `jk.toml`, with no `[project]` table; everything of the JVM is under `[java]` (`group`,
  the language level, `[java.dependencies]`, `[java.application]`, …), and a front end of its own
  says `pack = "node"` with a `[node]` table.
- **`[java] version = 25`** (bytecode target; the host JDK is already 25+). Prefer `version`, never
  `jdk = 17/21` — those force obsolete runtime downloads. Android keeps `version = 21` for that
  platform.
- **Versions are exact pins** (`h2 = "2.5.250"`, a catalog short name with its version, or a
  `group:artifact:version` string; a BOM-managed artifact is its catalog short name set to
  `"managed"`, or a versionless coordinate under a handle that is not the catalog name), and
  `jk update` moves them — the rule the template catalog follows. Four scenarios are not updated:
  the Netty port and Now in Android pin at the upstream tag they mirror, the two migration recipes'
  manifests are `jk import`'s output, and `supply-chain` holds `commons-io` below a fix on purpose.
- **A README names no version that `jk.toml` or `jk-lock.toml` holds.** It names the dependency
  and lets the manifest carry the number, so `jk update` never leaves a README behind; a TOML
  snippet elides it as `"…"`. A version the README alone carries (a `jk tool` command line, why a
  release is held back, an upstream tag) stays.
- **`jk-lock.toml` is committed** — one per scenario, at the workspace root. A clean clone builds
  the graph the lock describes, and `jk build` never re-resolves it; only the rows of jk's own
  plugins follow the jk that builds, so a newer jk rewrites their version. Commit a lock a
  released jk wrote, so those rows name a published release. For the two overlay scenarios the
  lock lives under `overlay/` and `setup.sh` copies it into the checkout.
- **`jk-guards.toml` in every scenario**, with the packs `jk new` writes for that kind of project:
  the framework pack where one exists (`spring`, `quarkus`, `android`; `monorepo` beside it for
  workspaces), the `library` pack for a plain app, CLI, library or plugin (explicit locales and
  charsets, `@NullMarked` packages, released and converged dependencies, a file-size ratchet), and
  a house baseline where the template ships no pack (a native CLI, a Kotlin CLI, Ktor, Micronaut,
  Grails, a front end). `jk guard` is clean everywhere; where a scenario has tests, the built-in
  `integration` suite and one `[test.suites.<tag>]` per other cost tag give every tagged test
  exactly one tier (`jk test -s <tag>`).
- **`[java.image]`** on the default base (a JRE of the project's `java`) with `aot-cache = true` on every runnable service.
- **Agent files at every scenario root**, written by `jk agents`: `AGENTS.md` with jk's section
  between the `<!-- BEGIN:jumpkick … -->` and `<!-- END:jumpkick -->` markers, `CLAUDE.md` importing it, and
  `.mcp.json` plus `.claude/settings.json` registering `jk mcp` and jk's hook. jk owns the section
  and a build refreshes it, so it is never edited by hand; a scenario's own agent rules go outside
  the markers. Other agents' files (`.gemini/`, `.cursor/`, …) are not committed, and jk's code
  graph is a build artifact under `target/`. `scripts/scenarios.py lint` checks the first two files.

## Running

Prerequisite: **JumpKick 0.74.3**. Every manifest here is in jk's `jk.toml` format (identity at
the top, the JVM's settings under `[java]`: `docs/manifest.md` in the jk repository), every lock was
written by 0.74.3, the starter guard packs are pinned at 0.74.3 and jk-plugin compiles against the
plugin SDK 0.74.3. A jk ships its starter guard packs at its own version only and refuses a pin at
any other: with a later jk, pin them at its version in `jk-guards.toml` and run `jk lock`. A
`jk.toml` in the Java-only jk's flat form is refused: `jk import` its POM or Gradle build again, or
move its keys under `[java]`.

```sh
# release install (`jk self update` moves an installed jk to the newest release)
curl -fsSL https://jumpkick.build/install.sh | bash

# then, in this repo:
cd 01-start/java-cli && jk build && jk run
cd ../../02-services/spring-boot-petshop && jk build && jk guard
```

Per-scenario detail lives in each directory's README. The two third-party checkouts have a
`setup.sh` that clones the pinned upstream and applies the `overlay/`:

```sh
cd 04-clients/nowinandroid && ./setup.sh && ./run.sh
cd ports/netty && ./setup.sh && ./run.sh
```

Network required throughout: Maven Central, Google Maven, and (for Android) the SDK
`repository2` feed. First runs download toolchains and dependencies; JumpKick's CAS makes repeat
runs warm.

## Scenario manifests

Every scenario has a `scenario.toml` saying how CI runs it:

```toml
cadence = "nightly"                  # pr | nightly | weekly | manual
needs   = ["docker"]                 # docker, android-sdk, graalvm, idle-host
check   = ["jk build", "jk test -s integration", "jk guard"]
dev     = true                       # also run under `jk dev` until its front doors answer
dev-checks = ["/api/hello=hello"]    # fetched through the first front door
refused = "…"                        # what a jk that refuses the scenario on purpose says: a run
                                     # that stops with it is refused as documented, not failed
```

The two Android scenarios declare `refused`: JumpKick 0.74 does not build Android (planned after
its first release) and says so before any work.

```sh
scripts/scenarios.py list --cadence nightly --have docker   # what a nightly with Docker runs
scripts/scenarios.py check 01-start/java-workspace          # run one scenario's checks
scripts/scenarios.py lint                                   # every scenario has a manifest, a README row and AGENTS.md, and
                                                            # JumpKick's own pins (guard packs, jk-plugin-sdk) match the jk that wrote the locks
```

jk's nightly examples job runs `list` and `check` from a clean checkout, so a new scenario needs
no change in jk.

## Role in CI / black-box testing

Treat this repository as the **out-of-tree acceptance surface**:

| Layer | Where |
|-------|--------|
| Fast unit / module tests | [jk](https://github.com/JumpKickOSS/jk) gate: `jk format` → `jk guard` → `jk build` |
| Integration / e2e (tagged) | [jk](https://github.com/JumpKickOSS/jk) `jk test -s integration` / `jk test -g` |
| **Product scenarios** | **This repo** — `jk build` / `test` / `guard` / `run` on real layouts |

When changing resolve, packaging, plugins, workspaces, guards, or the CLI↔engine wire, re-run the
scenarios that touch that surface (or the full set overnight). Failures here are product bugs
unless the scenario README documents a known gap.

## Contributing

- Prefer **small, focused** scenarios over kitchen-sink monorepos (except where the north star
  *is* large, e.g. Now in Android).
- Commit `jk-lock.toml`; run `jk guard` before you push and commit any baseline it writes.
- Keep READMEs short: what it demonstrates, the exact commands, known gaps.
- Do not invent a second build language — only declarative `jk.toml`.
