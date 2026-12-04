# 05-recipes/test/migrations — Flyway and Liquibase against a PostgreSQL Testcontainer

Flyway and Liquibase migrate a schema; the build has nothing to do with it. The migrations are
resources of the module — the Flyway scripts under `src/main/resources/db/migration`, the Liquibase
change log under `src/main/resources/db/changelog` — the application applies both at startup
(`Migrations.apply`: `flyway migrate`, then `liquibase update` through Liquibase's `CommandScope`),
and the tests prove them on two databases, one per tier:

| Tier | Test | Database |
|---|---|---|
| `jk test` | `MigrationsH2Test` | an in-memory H2, no Docker |
| `jk test -s integration` | `MigrationsPostgresTest` | a `postgres:18-alpine` Testcontainer |

```toml
[java.dependencies]
flyway-core       = "…"
flyway-postgresql = "…"    # Flyway's PostgreSQL support is its own module
liquibase-core    = "…"
postgresql        = "…"
h2                = "…"

[java.test-dependencies]
junit-jupiter             = "…"
testcontainers-postgresql = "org.testcontainers:testcontainers-postgresql:…"
slf4j-simple              = "…"
```

Nothing about migrations is in `jk.toml` beyond those libraries. The same scripts feed
[`05-recipes/codegen/jooq`](../../codegen/jooq/), where the `[java.jooq]` preset generates from them
without any database at all.

```sh
jk build                        # compiles, runs the unit tier on H2, packages target/migrations-1.0.0-SNAPSHOT.jar
jk test                         # Passed 2 tests
jk test -s integration          # Passed 1 test — starts the Postgres container, migrates it twice
jk run                          # flyway: 2 applied [1, 2] · liquibase: 1 change set(s) · tables: audit_log, customers, databasechangelog, databasechangeloglock, flyway_schema_history, orders
jk run                          # flyway: 0 applied [] · liquibase: 1 change set(s) · tables: …   (the H2 file under target/ is already migrated)
jk guard
```

`jk run` migrates the database named by `JDBC_URL` (`DB_USER`, `DB_PASSWORD`) in its environment,
an H2 file under `target/` when nothing is set: `JDBC_URL=jdbc:postgresql://localhost:5432/app
DB_USER=app DB_PASSWORD=app jk run`.

Testcontainers 2 publishes each module as `testcontainers-<module>`, so the PostgreSQL module is
the full coordinate `org.testcontainers:testcontainers-postgresql`, and the test imports
`org.testcontainers.postgresql.PostgreSQLContainer`.

## The integration tier needs a container runtime

Testcontainers talks to Docker's API. Docker Desktop and Docker Engine need no configuration;
rootless podman works through its socket with Ryuk off, since that helper wants a privileged
container:

```properties
# ~/.testcontainers.properties
tc.host=unix:///run/user/1000/podman/podman.sock
testcontainers.docker.socket.override=unix:///run/user/1000/podman/podman.sock
ryuk.disabled=true
```

Without a runtime `jk test -s integration` fails on the container start; the unit tier is
unaffected.

## The tools as commands

Outside the application — a shared development database, an `info`, a `repair`, a `validate` in
CI — each tool is a command against a database, run as a pinned [tool](https://github.com/JumpKickOSS/jk/blob/main/docs/user/java/README.md)
with the JDBC driver beside it and the URL through the tool's own variables (`FLYWAY_URL`,
`LIQUIBASE_COMMAND_URL`) or on the command line. Installed once, pinned, with the driver beside
it, each launcher is a command on `PATH`; against a Postgres on `localhost:5432` with `app`/`app`:

```sh
jk tool install org.flywaydb:flyway-commandline:12.9.0 --bin flyway --main org.flywaydb.commandline.Main \
  --with org.postgresql:postgresql

jk tool install org.liquibase:liquibase-core --bin liquibase --main liquibase.integration.commandline.LiquibaseCommandLine \
  --with org.postgresql:postgresql --with info.picocli:picocli

flyway -url=jdbc:postgresql://localhost:5432/app -user=app -password=app \
  -locations=filesystem:src/main/resources/db/migration migrate          # then: info | validate | repair
liquibase --url=jdbc:postgresql://localhost:5432/app --username=app --password=app \
  --changelog-file=db/changelog/db.changelog-master.yaml --search-path=src/main/resources update
```

Or run either without installing — the same coordinates, resolved once and cached. A coordinate
with no version takes the newest release:

```sh
jk tool run org.flywaydb:flyway-commandline:12.9.0 --main org.flywaydb.commandline.Main \
  --with org.postgresql:postgresql -- \
  -url=jdbc:postgresql://localhost:5432/app -user=app -password=app \
  -locations=filesystem:src/main/resources/db/migration migrate        # then: info | validate | repair

jk tool run org.liquibase:liquibase-core --main liquibase.integration.commandline.LiquibaseCommandLine \
  --with org.postgresql:postgresql --with info.picocli:picocli -- \
  --url=jdbc:postgresql://localhost:5432/app --username=app --password=app \
  --changelog-file=db/changelog/db.changelog-master.yaml --search-path=src/main/resources update
```

`liquibase-core`'s manifest names a launcher that wants a `LIQUIBASE_HOME`, so the command-line
class is named, and picocli, optional in its POM, rides along. The Flyway command line is pinned
behind the library: `flyway-commandline` 12.10.0 and later (13.x included) declare a runtime
dependency (`flyway-database-ignite`) that Maven Central does not carry, so their closure does not
resolve from Central; 12.9.0's does, and it applies these scripts unchanged.

`[test] system-properties` sets `liquibase.analytics.enabled` to false so the test JVMs never reach Liquibase's analytics host and both test tiers stay cacheable; a fresh `jk new` project does not run Liquibase.
