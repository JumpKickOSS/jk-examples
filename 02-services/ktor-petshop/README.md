# 02-services/ktor-petshop — Ktor + Koin + Exposed

An idiomatic multi-module Kotlin pet shop:

| Module | Role |
|--------|------|
| `domain` | `Pet` data class + `PetRepository` interface, package `com.example.petshop.domain`; a library, so `jk build` also writes its sources jar (the Dokka javadoc jar is not built by JumpKick 0.72), `[java.build-info]` puts `git.properties` in the jar |
| `app` | Ktor Netty, **Koin** DI, **Exposed** + **H2**, REST `/api/pets`, `testApplication` tests, `[java.image]` |

Every version is an exact pin: `kotlin` at the root, Ktor, Koin, Exposed (its 1.x API,
`org.jetbrains.exposed.v1.*`), H2 and Logback in `app`, `[java.dokka] version` in `domain`; `jk update`
moves them all.

It exercises:

- a Kotlin workspace with one root lock and inherited identity
- root-level test tiers (one `[test.suites.<tag>]` per cost tag beside the built-in `integration` suite), which run in every member
- the `monorepo` guard pack — `one-module-per-package` is why `domain` has its own package —
  plus a per-language file-size ratchet (`cap = { java = 800, kt = 600 }`)
- a Kotlin library's javadoc jar: `domain` has no `[java.application]`, so `jk build` writes
  `ktor-petshop-domain-0.1.0-SNAPSHOT-sources.jar` beside its jar, and `domain`'s `[java.dokka]
  version` asks for **Dokka**'s javadoc-format `-javadoc.jar` (a pinned, cached tool), what a
  Maven Central release ships; JumpKick 0.72 does not build it yet (`jk build` warns `built without
  dokka`)
- one `Application.module()` shared by `main` and the `testApplication` test, which hands it its
  own in-memory database

```sh
jk build
jk test -m ktor-petshop-app
jk run             # GET http://localhost:8080/api/pets (PORT overrides 8080)
jk guard
jk image -m ktor-petshop-app
```
