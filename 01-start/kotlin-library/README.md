# 01-start/kotlin-library — a published Kotlin library

The `library` template for Kotlin (`jk new -t library --lang kotlin`) as `jk new` writes it, its
`kotlin =` pin moved to the newest release, with the lock `jk lock` produced:

| What | Where |
|------|-------|
| A sources jar beside the jar — the library has no `[java.application]`, so `jk build` writes `kotlin-library-0.1.0-SNAPSHOT-sources.jar`; `[java.dokka] version` (an exact pin `jk update` moves) asks for Dokka's javadoc-format `-javadoc.jar`, the form a Maven Central release expects, which JumpKick 0.71 does not build yet (`jk build` warns `built without dokka`) | `target/` |
| `git.properties` in the jar — commit, branch, build time and version | `[java.build-info]` |
| The `library` guard pack (`no-unsafe-defaults`, `no-snapshot-versions`, `converge-versions`, `file-size`; `null-marked-packages` leaves a package of Kotlin classes alone out of scope) | `jk-guards.toml` |
| Exact pins: `kotlin`, and `junit-jupiter` as a catalog short name | `jk.toml` |
| Test tiers: the built-in `integration` suite and one `[test.suites.<tag>]` per other cost tag (`jk test -s <tag>`) | `jk.toml` |

```sh
jk build         # jar + sources jar under target/ (no Dokka javadoc jar in JumpKick 0.71)
jk test          # the unit tier
jk guard
jk publish       # dry-run by default
```
